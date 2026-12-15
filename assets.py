import re,os,json
ICON_DIR="/usr/local/lib/python3.12/dist-packages/material/templates/.icons/fontawesome"
ICONS={"solid":"language sun moon bullhorn triangle-exclamation hourglass-end copy qrcode database download upload chart-simple battery-three-quarters bolt shield-halved box-open signal rotate server house user headset id-card arrow-up-right-from-square check circle-info star book-open screwdriver-wrench globe wand-magic-sparkles xmark chevron-down circle-check circle-exclamation".split(),
"regular":["clock"],"brands":"telegram android apple windows linux".split()}
syms=[];missing=[]
for style,names in ICONS.items():
    for n in names:
        p=f"{ICON_DIR}/{style}/{n}.svg"
        if not os.path.exists(p): missing.append((style,n)); continue
        s=open(p).read()
        vb=re.search(r'viewBox="([^"]+)"',s).group(1)
        inner=re.sub(r'<!--.*?-->','',re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1)).strip()
        syms.append(f'<symbol id="i-{n}" viewBox="{vb}">{inner}</symbol>')
print("missing:",missing)
open("src/icons.html","w").write('<!-- Icons: Font Awesome Free 7 (CC BY 4.0, https://fontawesome.com/license/free) -->\n<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+"".join(syms)+'</defs></svg>')
# QR bundle
V="/usr/lib/node_modules/npm/node_modules/qrcode-terminal/vendor/QRCode"
order=["QRMode","QRErrorCorrectLevel","QRMath","QRMaskPattern","QRPolynomial","QRUtil","QRRSBlock","QRBitBuffer","QR8bitByte","index"]
out=["/* QRCode for JavaScript (c) 2009 Kazuhiko Arase, MIT license — http://www.d-project.com/ */","var QRC=(function(){var M={};function R(n){return M[n.replace('./','')]}"]
for f in order:
    code=open(f"{V}/{f}.js").read()
    code=re.sub(r'^\s*//.*$','',code,flags=re.M)
    key="index" if f=="index" else f
    out.append(f"M['{key}']=(function(){{var module={{exports:{{}}}};var require=R;{code}\nreturn module.exports;}})();")
out.append("return M['index'];})();")
js="\n".join(out)
open("src/qr_lib.js","w").write(js)
print(len(js),len(syms))
