// (Colar exatamente como está, sem acrescentar <?php: o WPCode já cuida disso.)
// Veloce: substitui os 3 "Códigos personalizados" do Elementor Pro (IDs 630, 631 e 698), que sumiram junto com o plugin.
// Colar no WPCode: Code Snippets > Adicionar novo > PHP Snippet > Inserção automática "Executar em todo lugar" > Ativar.
// 1) Google Consent Mode v2 ligado ao CookieAdmin (sem ele o Analytics perde a origem das visitas)
add_action( 'wp_head', function () { ?>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
(function () {
  function sim(v) { return v === true || v === "true"; }
  function ler() {
    try {
      var m = document.cookie.match(/(?:^|;\s*)cookieadmin_consent=([^;]+)/);
      return m ? JSON.parse(decodeURIComponent(m[1])) : null;
    } catch (e) { return null; }
  }
  function estado(c) {
    var a = false, k = false;
    if (c && sim(c.accept)) { a = k = true; }
    else if (c && !sim(c.reject)) { a = sim(c.analytics); k = sim(c.marketing); }
    var g = function (x) { return x ? "granted" : "denied"; };
    return { analytics_storage: g(a), ad_storage: g(k), ad_user_data: g(k), ad_personalization: g(k) };
  }
  // Entra antes dos comandos do Google que já estiverem na fila (o Site Kit e o GTM imprimem antes deste código).
  function args() { return arguments; }
  var c = ler(), ini = [args("consent", "default", Object.assign(estado(null), { wait_for_update: 500 })),
    args("set", "ads_data_redaction", true), args("set", "url_passthrough", true)];
  if (c) ini.push(args("consent", "update", estado(c)));
  if (dataLayer.push === Array.prototype.push) { dataLayer.unshift.apply(dataLayer, ini); }
  else { ini.forEach(function (x) { dataLayer.push(x); }); }
  // O CookieAdmin chama esta função sempre que o visitante salva a escolha de cookies.
  window.cookieadmin_update_gcm = function () {
    gtag("consent", "update", estado(ler() || (window.cookieadmin_is_consent || {}).action));
  };
})();
</script>
<?php }, 1 );
// 2) Aviso de cookies compacto no celular  3) Botão de WhatsApp acima do texto no topo, no celular
add_action( 'wp_head', function () { ?>
<style id="veloce-celular">
@media (max-width:767px){
 html body div.cookieadmin_law_container{left:10px!important;right:10px!important;width:auto!important;max-width:none!important;bottom:96px!important;z-index:2147483000!important}
 html body div.cookieadmin_law_container .cookieadmin_consent_inside{padding:12px 14px!important}
 html body div.cookieadmin_law_container #cookieadmin_notice_title{font-size:15px!important;margin:0 0 4px!important;padding:0!important}
 html body div.cookieadmin_law_container .cookieadmin_notice_con{padding:0!important}
 html body div.cookieadmin_law_container #cookieadmin_notice{font-size:13px!important;line-height:1.4!important;margin:0 0 10px!important}
 html body div.cookieadmin_law_container .cookieadmin_consent_btns{display:flex!important;flex-wrap:wrap!important;gap:6px!important}
 html body div.cookieadmin_law_container .cookieadmin_btn{flex:1 1 40%!important;margin:0!important;padding:10px 6px!important;font-size:12px!important;min-height:42px!important}
 html body div.cookieadmin_law_container .cookieadmin_accept_btn{flex-basis:100%!important;order:-1!important}
 html body div.cookieadmin_law_container .cookieadmin-poweredby{display:none!important}
}
@media (max-width:600px){
 .vlc .hero .wrap{display:flex;flex-direction:column;align-items:flex-start}
 .vlc .hero .kicker{order:1}
 .vlc .hero h1{order:2}
 .vlc .hero .btn:not(.alt){order:3;margin-top:4px}
 .vlc .hero p:not(.addr){order:4;margin-top:18px}
 .vlc .hero .btn.alt{order:5}
 .vlc .hero .addr{order:6}
}
</style>
<?php }, 99 );
