#!/usr/bin/env python3
"""Build xui-nexusnet.html and pasarguard-nexusnet.html from src/. Usage: python3 build.py"""
import re,os,sys
VERSION="3.6.2"
H=os.path.dirname(os.path.abspath(__file__));S=lambda f:open(os.path.join(H,"src",f),encoding="utf8").read()
OLD=os.path.join(H,"src","helpers.js")  # extracted helper blocks (jalali, apps, host parsing)
old=open(OLD,encoding="utf8").read()
def blk(name):
    m=re.search(r"/\*<<%s>>\*/(.*?)/\*<</%s>>\*/"%(name,name),old,re.S);return m.group(1).strip()

XUI_DATA='''const TV={
  sId:"{{ .sId }}",enabled:"{{ .enabled }}",isOnline:"{{ .isOnline }}",status:"",split:true,lifetime:"",created:"",
  downloadByte:"{{ .downloadByte }}",uploadByte:"{{ .uploadByte }}",totalByte:"{{ .totalByte }}",
  expire:"{{ .expire }}",lastOnline:"{{ .lastOnline }}",
  subUrl:"{{ .subUrl }}",subJsonUrl:"{{ .subJsonUrl }}",subClashUrl:"{{ .subClashUrl }}",
  subTitle:"{{ .subTitle }}",subSupportUrl:"{{ .subSupportUrl }}",
  announce:`{{ .announce }}`,
  links:`{{ range .links }}{{ . }}\\n{{ end }}`,
  emails:`{{ range .emails }}{{ . }}\\n{{ end }}`,
};'''
PG_DATA='''/* PasarGuard (Jinja2) injects: user, links, announce, announce_url, apps */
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
})();'''
FONT=''  # no third-party requests: system font stack (Vazirmatn is used if installed on the device)
FAV="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='14' fill='%2306b6d4'/%3E%3Cpath d='M8 16h16M16 8v16' stroke='%23fff' stroke-width='2.5' stroke-linecap='round'/%3E%3C/svg%3E"
_all=S("body.html")+S("main.js")+blk("APPS")
def _prune(ic):
    def keep(m):
        n=m.group(1);return m.group(0) if re.search(r"(?<![a-z0-9-])"+re.escape(n)+r"(?![a-z0-9-])",_all) else ""
    return re.sub(r'<symbol id="i-([a-z0-9-]+)".*?</symbol>',keep,ic,flags=re.S)
icons=_prune(S("icons.html"));qr=re.sub(r"\n\s+","\n",S("qr_lib.js"));css=re.sub(r"/\*.*?\*/","",S("theme.css"),flags=re.S);css=re.sub(r"\n\s*","\n",css).strip()
body=S("body.html").replace("<!--NXT_ICONS-->",icons)
body=re.sub(r"\[\[i:([a-z0-9-]+)\]\]",lambda m:'<svg class="i" aria-hidden="true"><use href="#i-%s"/></svg>'%m.group(1),body)
def page(title,data):
    js=S("main.js").replace("/*@@DATA@@*/",data).replace("/*@@JALALI@@*/",blk("JALALI")).replace("/*@@APPS@@*/",blk("APPS")).replace("/*@@HOSTX@@*/",blk("HOSTX")).replace("/*@@APP_ICONS@@*/",_app_icons())
    return ('<!DOCTYPE html>\n<html lang="fa" dir="rtl" data-theme="dark">\n<head>\n<meta charset="UTF-8"/>\n'
      '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"/>\n<meta name="color-scheme" content="dark light"/>\n<meta name="theme-color" content="#020617"/>\n'
      '<!-- NexusNet-Sub v%s -->\n<link rel="icon" href="%s"/>\n<title>%s</title>\n<style>\n%s\n</style>\n</head>\n<body>\n%s\n<script>\n%s\n</script>\n<script>\n%s\n%s\n</script>\n</body>\n</html>\n')%(VERSION,FAV,title,css,body,qr,FONT,js)
def _app_icons():
    import glob,base64,io
    d=os.path.join(H,"src","appicons");items=[]
    for f in sorted(glob.glob(os.path.join(d,"*"))):
        stem,ext=os.path.splitext(os.path.basename(f));ext=ext.lower();key=re.sub(r"[^a-z0-9]","",stem.lower())
        if not key or ext not in(".png",".webp",".jpg",".jpeg",".svg"): continue
        raw=open(f,"rb").read()
        if ext==".svg": mime,data="image/svg+xml",raw
        else:
            try:
                from PIL import Image
                im=Image.open(io.BytesIO(raw)).convert("RGBA");im.thumbnail((72,72));buf=io.BytesIO();im.save(buf,"PNG",optimize=True);mime,data="image/png",buf.getvalue()
            except ImportError: mime,data="image/"+("jpeg" if ext in(".jpg",".jpeg") else ext[1:]),raw
        items.append('"%s":"data:%s;base64,%s"'%(key,mime,base64.b64encode(data).decode()))
    return ",".join(items)
out=os.path.join(H,"out");os.makedirs(out,exist_ok=True)
for fn,title,data in(("xui-nexusnet.html","{{ .subTitle }}",XUI_DATA),("pasarguard-nexusnet.html","Subscription",PG_DATA)):
    html=page(title,data);open(os.path.join(out,fn),"w",encoding="utf8").write(html);print(fn,len(html))
