# Oeffentliche Seiten fuer den App Store. Erst mit Kontaktadresse erzeugen: python3 seiten.py name@beispiel.ch
import sys,pathlib
P=pathlib.Path(__file__).parent/'public'
CSS="@font-face{font-family:T;src:url(titan-one-latin-400-normal.woff2)}@font-face{font-family:N;font-weight:700;src:url(nunito-latin-700-normal.woff2)}@font-face{font-family:N;font-weight:900;src:url(nunito-latin-900-normal.woff2)}body{margin:0;background:#fff6ec;color:#2b1230;font:700 17px/1.55 N,system-ui,sans-serif}main{max-width:660px;margin:0 auto;padding:36px 20px 60px}h1,h2{font-family:T,sans-serif;font-weight:400;color:#8d2f5c;line-height:1.15;text-wrap:balance}h1{font-size:36px;margin:0 0 6px}h2{font-size:23px;margin:34px 0 6px}a{color:#8d2f5c}li{margin:6px 0}p{margin:8px 0}"
def seite(t,body):return f'<!DOCTYPE html>\n<html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} – Mamageddon</title><link rel="icon" href="icon-192.png"><style>{CSS}</style></head><body><main>{body}</main></body></html>\n'
DAT='''<h1>Datenschutz</h1><p>Gilt für das Spiel Mamageddon im Browser und als iPhone-App. Stand: 1. Januar 2027.</p>
<h2>Kurz gesagt</h2><ul><li>Du kannst ohne Konto und ohne Namen spielen.</li><li>Keine Werbung, kein Tracking, kein Verkauf von Daten.</li><li>Für die Rangliste speichern wir nur, was du freiwillig angibst, und deine Punkte.</li></ul>
<h2>Wer verantwortlich ist</h2><p>Matijas Lovric, Schweiz<br><a href="mailto:{M}">{M}</a></p>
<h2>Auf deinem Gerät</h2><p>Spielstand, Sterne, Münzen, Designs, Einstellungen und dein Spitzname bleiben auf deinem Gerät. Wenn du die App oder die Browserdaten löschst, sind sie weg.</p>
<h2>Auf unserem Server</h2><p>Nur wenn du einen Spitznamen einträgst, speichern wir für die Rangliste:</p><ul><li>Spitzname und, falls gewählt, Flagge</li><li>deine Punkte und wann du sie erreicht hast</li><li>eine zufällige Kennung, damit du deinen Eintrag ändern und löschen kannst</li><li>wenn du einen Namen meldest: den gemeldeten Namen und deine zufällige Kennung, damit wir die Meldung prüfen können</li></ul><p>Spitzname, Flagge und Punkte sind für alle sichtbar. Nimm deshalb nicht deinen vollen Namen. Tagespunkte löschen wir nach 30 Tagen, den übrigen Eintrag, sobald du ihn löschst.</p>
<h2>Statistik</h2><p>Wir zählen, wie oft Levels gestartet, gewonnen und verloren werden, welche Designs freigeschaltet werden, wie oft geteilt wird und wie viele Besuche über unsere Links bei TikTok, Instagram und in Werbung kommen. Diese Zahlen enthalten weder Namen noch Kennung.</p>
<h2>Hosting</h2><p>Das Spiel läuft bei Railway (Railway Corporation, USA) auf Servern in Europa. Beim Abruf verarbeitet der Anbieter technisch notwendig deine IP-Adresse. Zum Schutz vor Missbrauch zählen wir Anfragen pro IP-Adresse für höchstens eine Minute im Arbeitsspeicher.</p>
<h2>Game Center</h2><p>Wenn du in der iPhone-App bei Game Center angemeldet bist, gehen Punkte und Erfolge an Apple. Dafür gilt die Datenschutzerklärung von Apple. Du kannst Game Center in den iPhone-Einstellungen ausschalten.</p>
<h2>Herausforderungen</h2><p>Wenn du jemanden herausforderst, stehen dein Spitzname und deine Punkte im Link, den du verschickst.</p>
<h2>Deine Rechte</h2><p>Deinen Eintrag löschst du im Spiel unter «Rangliste» mit «Mich löschen». Für Auskunft, Berichtigung oder Löschung kannst du uns auch schreiben. Du kannst dich ausserdem an die Datenschutzbehörde wenden, in der Schweiz an den EDÖB.</p>
<h2>Kinder</h2><p>Kinder sollen keinen echten Namen eintragen. Eltern können uns jederzeit schreiben, dann löschen wir einen Eintrag.</p>'''
SUP='''<h1>Hilfe zu Mamageddon</h1><p>Etwas klemmt, oder du hast eine Idee? Schreib uns: <a href="mailto:{M}">{M}</a></p>
<h2>Wie werfe ich im Bogen?</h2><p>Wisch nicht gerade, sondern in einem leichten Bogen. So kommst du an Hindernissen und Deckeln vorbei und bekommst 25 % mehr Punkte.</p>
<h2>Mein Spielstand ist weg</h2><p>Der Spielstand liegt nur auf deinem Gerät. Wenn du die App oder die Browserdaten löschst, können wir ihn nicht zurückholen.</p>
<h2>Die Rangliste zeigt mich nicht</h2><p>Trag unter «Rangliste» einen Spitznamen ein und spiel eine Runde mit Internetverbindung.</p>
<h2>Wie lösche ich meinen Eintrag?</h2><p>Öffne «Rangliste» und tippe auf «Mich löschen».</p><h2>Wie melde ich einen unpassenden Namen?</h2><p>Öffne «Rangliste», tippe beim Namen auf «⋯» und dann auf «Melden». Wir prüfen Meldungen innerhalb von 24 Stunden. Mit «Ausblenden» siehst du diesen Spieler nicht mehr.</p>
<h2>Ich höre nichts</h2><p>Schalte den Stummschalter am iPhone aus und prüf in der Pause, ob «Ton» und «Musik» eingeschaltet sind.</p>
<p><a href="/">Zum Spiel</a> · <a href="datenschutz.html">Datenschutz</a></p>'''
if __name__=='__main__':
    m=sys.argv[1];assert '@' in m;z=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else P
    (z/'datenschutz.html').write_text(seite('Datenschutz',DAT.replace('{M}',m)));(z/'support.html').write_text(seite('Hilfe',SUP.replace('{M}',m)));print('Seiten erzeugt')
