# Mamageddon iOS-App

Die App enthält das gleiche Spiel wie die Web-App (`../public`) und läuft offline. Nur die Rangliste braucht Internet.

- Bundle-ID: `ch.mlovric.mamageddon` (nach der ersten Veröffentlichung nicht mehr änderbar)
- iPhone, Hochformat, ab iOS 16, Capacitor 9, Node 24
- Cloud-Build: `../codemagic.yaml`, lädt nach TestFlight hoch

Auf einem Mac: `npm ci && python3 build_www.py && npx cap sync ios && npx cap open ios`
