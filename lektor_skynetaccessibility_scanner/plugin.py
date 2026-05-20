"""
lektor_skynetaccessibility_scanner/plugin.py
"""

import os
import shutil

import jinja2
from flask import Blueprint, send_from_directory
from lektor.pluginsystem import Plugin
from lektor.reporter import reporter


PLUGIN_DIR   = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR   = os.path.join(PLUGIN_DIR, "static")
TMPL_DIR     = os.path.join(PLUGIN_DIR, "templates")

ADMIN_PREFIX  = "/admin/skynetaccessibility-scanner"
STATIC_PREFIX = ADMIN_PREFIX + "/static"

# ---------------------------------------------------------------------------
# Floating button injected into site pages
# ---------------------------------------------------------------------------
_TOOLBAR_HTML = """
<!-- SkynetAccessibility Scanner toolbar -->
<style>
  #skynet-scanner-btn {{
    position: fixed;
    bottom: 20px;
    right: 20px;
    z-index: 999999;
    background: #420083;
    color: #fff;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 13px;
    font-weight: 600;
    padding: 10px 16px;
    border-radius: 8px;
    text-decoration: none;
    box-shadow: 0 4px 12px rgba(0,0,0,0.25);
    display: flex;
    align-items: center;
    gap: 8px;
    transition: background 0.2s;
  }}
  #skynet-scanner-btn:hover {{ background: #fffff; }}
</style>
<a id="skynet-scanner-btn" href="{admin_url}" target="_blank">
  &#9855; skynetAccessibility Scanner
</a>
"""

# ---------------------------------------------------------------------------
# Script injected INTO the Lektor admin React app to add sidebar link
# ---------------------------------------------------------------------------
_ADMIN_SIDEBAR_SCRIPT = """
<style>
  #skynet-sidebar-link a {
    color: #77304c !important;
    text-decoration: none !important;
    font-weight: 600;
    background-color: #ffffff !important;  /* white background */
    padding: 4px 8px;
    border-radius: 4px;
  }
  #skynet-sidebar-link a:hover {
    text-decoration: underline !important;
  }
</style>
<script>
(function injectSkynetSidebarLink() {
  var SKYNET_ID    = 'skynet-sidebar-link';
  var SKYNET_URL   = '/admin/skynetaccessibility-scanner/';
  var SKYNET_LABEL = 'SkynetAccessibility Scanner';

  function findPageActionsHeading() {
    var all = document.querySelectorAll('h4, h3, h2');
    for (var i = 0; i < all.length; i++) {
      if (all[i].textContent.trim() === 'Page Actions') {
        return all[i];
      }
    }
    return null;
  }

  function tryInject() {
    if (document.getElementById(SKYNET_ID)) return;

    var heading = findPageActionsHeading();
    if (!heading) return;

    var section = heading.closest('div') || heading.parentElement;
    var ul = section ? section.querySelector('ul') : null;
    if (!ul) return;

    var li        = document.createElement('li');
    li.id         = SKYNET_ID;

    var a         = document.createElement('a');
    a.href        = SKYNET_URL;
    a.target      = '_blank';
    a.rel         = 'noopener noreferrer';
    a.title       = 'Open SkynetAccessibility Scanner';
    a.textContent = SKYNET_LABEL;

    // Inherit Lektor's own link classes for identical styling
    var siblingLink = ul.querySelector('li a');
    if (siblingLink) { a.className = siblingLink.className; }

    li.appendChild(a);
    ul.appendChild(li);
  }

  if (document.readyState !== 'loading') {
    tryInject();
  } else {
    document.addEventListener('DOMContentLoaded', tryInject);
  }

  // Re-inject after every React re-render
  var observer = new MutationObserver(function() {
    if (!document.getElementById(SKYNET_ID)) { tryInject(); }
  });

  function startObserver() {
    if (document.body) {
      observer.observe(document.body, { childList: true, subtree: true });
    } else {
      setTimeout(startObserver, 50);
    }
  }
  startObserver();
})();
</script>
"""

# ---------------------------------------------------------------------------
def _build_dashboard_html(static_prefix, website_domain=""):
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(TMPL_DIR),
        autoescape=jinja2.select_autoescape(["html"]),
    )
    return env.get_template("scanner_dashboard.html").render(
        website_domain=website_domain,
        static_prefix=static_prefix,
        page_title="SkynetAccessibility Scanner",
    )


def _copy_static_assets(src_dir, dest_dir):
    if not os.path.isdir(src_dir):
        return
    for root, _dirs, files in os.walk(src_dir):
        rel    = os.path.relpath(root, src_dir)
        target = os.path.join(dest_dir, rel)
        os.makedirs(target, exist_ok=True)
        for fname in files:
            shutil.copy2(os.path.join(root, fname), os.path.join(target, fname))


# ---------------------------------------------------------------------------
class SkynetAccessibilityPlugin(Plugin):
    name        = "SkynetAccessibility Scanner"
    description = (
        "Integrates the SkynetAccessibility Scanner dashboard into your "
        "Lektor admin panel and site for WCAG/ADA compliance monitoring."
    )

    def _page_path(self):
        cfg = self.get_config()
        raw = cfg.get("scanner.page_path", "/skynet-scanner")
        return "/" + raw.strip("/")

    def _static_prefix_build(self):
        return self._page_path() + "/static"

    def _website_domain(self):
        cfg = self.get_config()
        return cfg.get("scanner.website_domain", "").strip()

    def on_setup_env(self, **extra):
        self.env.jinja_env.globals["skynet_scanner_url"] = self._page_path()
        self.env.jinja_env.globals["skynet_admin_url"]   = ADMIN_PREFIX + "/"

        self.env.jinja_env.loader = jinja2.ChoiceLoader([
            self.env.jinja_env.loader,
            jinja2.FileSystemLoader(TMPL_DIR),
        ])

        self._register_admin_blueprint()
        self._inject_into_admin_ui()
        self._inject_toolbar()

    # ── Admin blueprint ────────────────────────────────────────────────────

    def _register_admin_blueprint(self):
        plugin_self = self
        static_dir  = STATIC_DIR

        bp = Blueprint(
            "skynet_accessibility_admin",
            __name__,
            url_prefix=ADMIN_PREFIX,
        )

        @bp.route("/")
        @bp.route("")
        def admin_dashboard():
            dashboard_html = _build_dashboard_html(
                static_prefix=STATIC_PREFIX,
                website_domain=plugin_self._website_domain(),
            )
            return _ADMIN_CHROME_TMPL.replace("{{DASHBOARD_HTML}}", dashboard_html)

        @bp.route("/static/<path:filename>")
        def admin_static(filename):
            return send_from_directory(static_dir, filename)

        try:
            from lektor.admin.webui import WebUI

            _orig_init = WebUI.__init__

            def _patched_init(self_wui, *args, **kwargs):
                _orig_init(self_wui, *args, **kwargs)
                if "skynet_accessibility_admin" not in self_wui.blueprints:
                    self_wui.register_blueprint(bp)
                    reporter.report_generic(
                        "[SkynetAccessibility] Admin page registered: "
                        + ADMIN_PREFIX + "/"
                    )

            if not getattr(WebUI.__init__, "_skynet_bp_patched", False):
                _patched_init._skynet_bp_patched = True
                WebUI.__init__ = _patched_init

            reporter.report_generic(
                "[SkynetAccessibility] Admin blueprint hook installed."
            )

        except Exception as exc:
            reporter.report_generic(
                f"[SkynetAccessibility] Admin blueprint registration skipped: {exc}"
            )

    # ── Inject sidebar link INTO Lektor admin React app ────────────────────

    def _inject_into_admin_ui(self):
        """
        Patches the Lektor admin HTML response to inject a JavaScript snippet
        that waits for React to render the sidebar, then appends an
        'skynetAccessibility Scanner' link under the 'Page Actions' section — styled
        exactly like the existing Edit / Preview / Open in Explorer links.
        """
        try:
            from lektor.admin.webui import WebUI
            from flask import make_response

            _prev_init = getattr(WebUI.__init__, "_skynet_prev_init", WebUI.__init__)

            def _patched_webui_init(self_wui, *args, **kwargs):
                _prev_init(self_wui, *args, **kwargs)

                endpoints_to_patch = []
                for rule in self_wui.url_map.iter_rules():
                    if rule.rule.startswith("/admin/") and \
                       "skynet" not in rule.endpoint:
                        endpoints_to_patch.append(rule.endpoint)

                for endpoint in endpoints_to_patch:
                    orig_view = self_wui.view_functions.get(endpoint)
                    if orig_view is None:
                        continue

                    def make_wrapper(orig):
                        def _wrapped(**kw):
                            resp = make_response(orig(**kw))
                            ct   = resp.content_type or ""
                            if "text/html" in ct:
                                try:
                                    data = resp.get_data(as_text=True)
                                    if "</body>" in data:
                                        data = data.replace(
                                            "</body>",
                                            _ADMIN_SIDEBAR_SCRIPT + "</body>",
                                            1,
                                        )
                                        resp.set_data(data.encode("utf-8"))
                                except Exception:
                                    pass
                            return resp
                        _wrapped.__name__ = orig.__name__
                        return _wrapped

                    self_wui.view_functions[endpoint] = make_wrapper(orig_view)

                reporter.report_generic(
                    "[SkynetAccessibility] Admin sidebar link injected into "
                    + str(len(endpoints_to_patch)) + " admin endpoints."
                )

            _patched_webui_init._skynet_prev_init = _prev_init
            _patched_webui_init._skynet_admin_patched = True

            if not getattr(WebUI.__init__, "_skynet_admin_patched", False):
                WebUI.__init__ = _patched_webui_init

        except Exception as exc:
            reporter.report_generic(
                f"[SkynetAccessibility] Admin UI injection skipped: {exc}"
            )

    # ── Inject toolbar into site pages ─────────────────────────────────────

    def _inject_toolbar(self):
        plugin_self = self

        try:
            import lektor.admin.modules.serve as _serve

            _orig = _serve.serve_up_artifact

            def _patched(path):
                # Skip toolbar injection for root, empty paths, admin, and
                # the scanner page itself to avoid hijacking the Lektor frontend.
                if not path or path in ("", "/") or path.startswith("admin") or path.startswith(
                    plugin_self._page_path().lstrip("/")
                ):
                    return _orig(path)

                response = _orig(path)
                ct = getattr(response, "content_type", "") or ""
                if "text/html" not in ct:
                    return response
                try:
                    data    = response.get_data(as_text=True)
                    toolbar = _TOOLBAR_HTML.format(admin_url=ADMIN_PREFIX + "/")
                    data    = data.replace("</body>", toolbar + "</body>", 1) \
                              if "</body>" in data else data + toolbar
                    response.set_data(data.encode("utf-8"))
                except Exception:
                    pass
                return response

            _serve.serve_up_artifact = _patched
            reporter.report_generic(
                "[SkynetAccessibility] Site toolbar injection active."
            )

        except Exception as exc:
            reporter.report_generic(
                f"[SkynetAccessibility] Site toolbar injection skipped: {exc}"
            )

    # ── Build hooks ────────────────────────────────────────────────────────

    def on_before_build_all(self, builder, **extra):
        dest = os.path.join(
            builder.destination_path,
            self._page_path().lstrip("/"),
            "static",
        )
        _copy_static_assets(STATIC_DIR, dest)
        reporter.report_generic("[SkynetAccessibility] Static assets → " + dest)

    def on_after_build_all(self, builder, **extra):
        page_path  = self._page_path()
        output_dir = os.path.join(builder.destination_path, page_path.lstrip("/"))
        os.makedirs(output_dir, exist_ok=True)

        html     = _build_dashboard_html(
            static_prefix=self._static_prefix_build(),
            website_domain=self._website_domain(),
        )
        out_file = os.path.join(output_dir, "index.html")
        with open(out_file, "w", encoding="utf-8") as fh:
            fh.write(html)

        reporter.report_generic("[SkynetAccessibility] Scanner page → " + out_file)
        reporter.report_generic(
            "[SkynetAccessibility] Admin access: "
            "http://127.0.0.1:5000" + ADMIN_PREFIX + "/"
        )


# ---------------------------------------------------------------------------
# Admin chrome wrapper
# ---------------------------------------------------------------------------
_ADMIN_CHROME_TMPL = """\
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>SkynetAccessibility Scanner \u2014 Lektor Admin</title>
  <style>
    *, *::before, *::after { box-sizing: border-box; }
    html, body { margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI",
                   Roboto, "Helvetica Neue", Arial, sans-serif;
      background: #f4f4f8;
    }
    .sn-topbar {
      background: #420083;
      color: #fff;
      padding: 0 20px;
      height: 48px;
      display: flex;
      align-items: center;
      gap: 14px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.3);
      position: sticky;
      top: 0;
      z-index: 10000;
    }
    .sn-topbar .brand {
      font-weight: 700;
      font-size: 15px;
      color: #fff;
      letter-spacing: 0.02em;
      white-space: nowrap;
    }
    .sn-topbar .sep { color: rgba(255,255,255,0.3); user-select: none; }
    .sn-topbar a {
      color: rgba(255,255,255,0.82);
      text-decoration: none;
      font-size: 13px;
      display: flex;
      align-items: center;
      gap: 5px;
      padding: 5px 10px;
      border-radius: 4px;
      white-space: nowrap;
      transition: background 0.15s, color 0.15s;
    }
    .sn-topbar a:hover { background: rgba(255,255,255,0.15); color: #fff; }
    .sn-topbar a.active { background: rgba(255,255,255,0.2); color: #fff; font-weight: 600; }
    .sn-topbar .spacer { flex: 1; }
    .sn-noticebar {
      background: #f0ebff;
      border-bottom: 1px solid #d5c8f5;
      padding: 8px 20px;
      font-size: 12px;
      color: #5a3d8a;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .sn-noticebar strong { color: #420083; }
  </style>
</head>
<body>
  <nav class="sn-topbar" role="navigation" aria-label="Admin navigation">
    <span class="brand">SkynetAccessibility Scanner</span>
    <span class="sep">|</span>
    <a href="/admin/">
      <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24"
           fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"
           stroke-linejoin="round"><polyline points="15 18 9 12 15 6"/></svg>
      Lektor Admin
    </a>
    <span class="sep">/</span>
    <a href="/admin/skynetaccessibility-scanner/" class="active" aria-current="page">
      Scanner Dashboard
    </a>
  </nav>
  {{DASHBOARD_HTML}}
</body>
</html>
"""