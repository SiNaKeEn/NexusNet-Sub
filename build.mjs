#!/usr/bin/env bun
// Build xui-nexusnet.html and pasarguard-nexusnet.html from src/.
// Usage: bun build.mjs   (or python3 build.py — both produce the same files)
import { readFileSync, writeFileSync, mkdirSync, readdirSync, existsSync } from "node:fs";
import { join, dirname, extname, basename } from "node:path";
import { fileURLToPath } from "node:url";

const VERSION = "3.6.1";
const H = dirname(fileURLToPath(import.meta.url));
const S = f => readFileSync(join(H, "src", f), "utf8");
const old = S("helpers.js");
const blk = name => {
  const m = old.match(new RegExp("/\\*<<" + name + ">>\\*/([\\s\\S]*?)/\\*<</" + name + ">>\\*/"));
  return m[1].trim();
};

const XUI_DATA = [
  "const TV={",
  '  sId:"{{ .sId }}",enabled:"{{ .enabled }}",isOnline:"{{ .isOnline }}",status:"",split:true,lifetime:"",created:"",',
  '  downloadByte:"{{ .downloadByte }}",uploadByte:"{{ .uploadByte }}",totalByte:"{{ .totalByte }}",',
  '  expire:"{{ .expire }}",lastOnline:"{{ .lastOnline }}",',
  '  subUrl:"{{ .subUrl }}",subJsonUrl:"{{ .subJsonUrl }}",subClashUrl:"{{ .subClashUrl }}",',
  '  subTitle:"{{ .subTitle }}",subSupportUrl:"{{ .subSupportUrl }}",',
  "  announce:`{{ .announce }}`,",
  "  links:`{{ range .links }}{{ . }}\\n{{ end }}`,",
  "  emails:`{{ range .emails }}{{ . }}\\n{{ end }}`,",
  "};",
].join("\n");

const PG_DATA = `/* PasarGuard (Jinja2) injects: user, links, announce, announce_url, apps */
const _UD = {% if user %}{% set _ust = user.status.value if (user.status and user.status.value is defined) else (user.status|string if user.status else 'active') %}{% set user_data = {
  'id': user.id,
  'username': user.username,
  'status': _ust,
  'used_traffic': user.used_traffic,
  'lifetime_used_traffic': user.lifetime_used_traffic,
  'data_limit': user.data_limit,
  'expire': ((user.expire.isoformat() if user.expire.isoformat is defined else (user.expire|string)) if user.expire else None),
  'online_at': ((user.online_at.isoformat() if user.online_at.isoformat is defined else (user.online_at|string)) if user.online_at else None),
  'created_at': ((user.created_at.isoformat() if user.created_at.isoformat is defined else (user.created_at|string)) if user.created_at else None)
} %}{{ user_data | tojson | safe }}{% else %}null{% endif %};
const _LINKS = {% if links is defined %}{{ links | tojson | safe }}{% else %}[]{% endif %};
{% set _apps = [] %}{% if apps is defined %}{% for a in apps %}{% set _dls = [] %}{% for d in (a.download_links or []) %}{% set _ = _dls.append({'name': d.name, 'url': d.url, 'language': (d.language.value if d.language.value is defined else (d.language|string))}) %}{% endfor %}{% set _ = _apps.append({'name': a.name, 'platform': (a.platform.value if a.platform.value is defined else (a.platform|string)), 'icon_url': a.icon_url or '', 'import_url': a.import_url or '', 'description': a.description or {}, 'recommended': a.recommended, 'download_links': _dls}) %}{% endfor %}{% endif %}
const _PANEL_APPS = {{ _apps | tojson | safe }};
const _ANNOUNCE = {% if announce %}{{ announce | tojson | safe }}{% else %}""{% endif %};
const _ANNOUNCE_URL = {% if announce_url is defined and announce_url %}{{ announce_url | tojson | safe }}{% else %}""{% endif %};
const TV=(function(){
  const u=_UD||{},arr=Array.isArray(_LINKS)?_LINKS:[];
  const st=String(u.status||"active").toLowerCase();
  return{
    sId:String(u.id||""),enabled:(st==="active"||st==="on_hold")?"true":"false",status:st,isOnline:"false",split:false,
    downloadByte:String(u.used_traffic||0),uploadByte:"0",totalByte:String(u.data_limit||0),
    lifetime:String(u.lifetime_used_traffic||0),created:u.created_at?String(u.created_at):"",
    expire:u.expire?String(u.expire):"",lastOnline:u.online_at?String(u.online_at):"",
    subUrl:location.href.split(/[?#]/)[0],subJsonUrl:"",subClashUrl:"",subTitle:"",subSupportUrl:"",
    announce:typeof _ANNOUNCE==="string"?_ANNOUNCE:"",
    announceUrl:typeof _ANNOUNCE_URL==="string"?_ANNOUNCE_URL:"",
    links:arr.join("\\n"),emails:String(u.username||"")
  };
})();`;

const FONT = "";
const FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%2306b6d4'/%3E%3Cpath d='M8 16h16M16 8v16' stroke='%23fff' stroke-width='2.5' stroke-linecap='round'/%3E%3C/svg%3E";

const allSrc = S("body.html") + S("main.js") + blk("APPS");
const pruned = S("icons.html").replace(/<symbol id="i-([a-z0-9-]+)".*?<\/symbol>/gs, (m, n) =>
  new RegExp("(?<![a-z0-9-])" + n.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "(?![a-z0-9-])").test(allSrc) ? m : ""
);
const qr = S("qr_lib.js").replace(/\n\s+/g, "\n");
const css = S("theme.css").replace(/\/\*.*?\*\//gs, "").replace(/\n\s*/g, "\n").trim();

const replaceIcons = s => s.replace(/\[\[i:([a-z0-9-]+)\]\]/g, (_, n) => `<svg class="i" aria-hidden="true"><use href="#i-${n}"/></svg>`);
const body = replaceIcons(S("body.html").replace("<!--NXT_ICONS-->", pruned));

function appIcons() {
  const d = join(H, "src", "appicons");
  if (!existsSync(d)) return "";
  const items = [];
  for (const f of readdirSync(d).sort()) {
    const ext = extname(f).toLowerCase();
    const key = basename(f, extname(f)).toLowerCase().replace(/[^a-z0-9]/g, "");
    if (!key || ![".png", ".webp", ".jpg", ".jpeg", ".svg"].includes(ext)) continue;
    const raw = readFileSync(join(d, f));
    let mime = "image/" + (ext === ".jpg" ? "jpeg" : ext.slice(1));
    if (ext === ".svg") mime = "image/svg+xml";
    items.push(`"${key}":"data:${mime};base64,${raw.toString("base64")}"`);
  }
  return items.join(",");
}

function page(title, data) {
  const js = S("main.js")
    .replace("/*@@DATA@@*/", () => data)
    .replace("/*@@JALALI@@*/", () => blk("JALALI"))
    .replace("/*@@APPS@@*/", () => blk("APPS"))
    .replace("/*@@HOSTX@@*/", () => blk("HOSTX"))
    .replace("/*@@APP_ICONS@@*/", () => appIcons());
  return `<!DOCTYPE html>
<html lang="fa" dir="rtl" data-theme="dark">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"/>
<meta name="color-scheme" content="dark light"/>
<meta name="theme-color" content="#020617"/>
<!-- NexusNet-Sub v${VERSION} -->
<link rel="icon" href="${FAV}"/>
<title>${title}</title>
<style>
${css}
</style>
</head>
<body>
${body}
<script>
${qr}
</script>
<script>
${FONT}
${js}
</script>
</body>
</html>
`;
}

const out = join(H, "out");
mkdirSync(out, { recursive: true });
for (const [fn, title, data] of [["xui-nexusnet.html", "{{ .subTitle }}", XUI_DATA], ["pasarguard-nexusnet.html", "Subscription", PG_DATA]]) {
  const html = page(title, data);
  writeFileSync(join(out, fn), html, "utf8");
  console.log(fn, html.length);
}
