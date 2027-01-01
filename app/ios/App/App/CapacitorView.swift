import SwiftUI
import Capacitor
import GameKit

public struct CapacitorView: UIViewControllerRepresentable {
    public func makeUIViewController(context: Context) -> CAPBridgeViewController {
        SpielViewController()
    }

    public func updateUIViewController(_ vc: CAPBridgeViewController, context: Context) {}
}

/// Meldet die eigenen Erweiterungen an, bevor das Spiel geladen wird.
class SpielViewController: CAPBridgeViewController {
    override func capacitorDidLoad() {
        bridge?.registerPluginInstance(GameCenterPlugin())
    }
}

/// Game Center: Anmeldung, Bestenlisten und Erfolge. Im Spiel erreichbar als Capacitor.Plugins.GameCenter
@objc(GameCenterPlugin)
public class GameCenterPlugin: CAPPlugin, CAPBridgedPlugin, GKGameCenterControllerDelegate {
    public let identifier = "GameCenterPlugin"
    public let jsName = "GameCenter"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "login", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "score", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "achieve", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "show", returnType: CAPPluginReturnPromise)
    ]

    /// Apple ruft den Handler auch spaeter wieder auf, darum wird der Aufruf nur einmal beantwortet.
    @objc public func login(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            if GKLocalPlayer.local.isAuthenticated {
                call.resolve(["ok": true])
                return
            }
            var offen: CAPPluginCall? = call
            GKLocalPlayer.local.authenticateHandler = { [weak self] anmeldung, _ in
                if let anmeldung = anmeldung {
                    self?.bridge?.viewController?.present(anmeldung, animated: true)
                    return
                }
                offen?.resolve(["ok": GKLocalPlayer.local.isAuthenticated])
                offen = nil
            }
        }
    }

    @objc public func score(_ call: CAPPluginCall) {
        guard GKLocalPlayer.local.isAuthenticated, let board = call.getString("board"), let value = call.getInt("value") else {
            call.resolve(["ok": false])
            return
        }
        GKLeaderboard.submitScore(value, context: 0, player: GKLocalPlayer.local, leaderboardIDs: [board]) { error in
            call.resolve(["ok": error == nil])
        }
    }

    @objc public func achieve(_ call: CAPPluginCall) {
        guard GKLocalPlayer.local.isAuthenticated, let ids = call.getArray("ids", String.self), !ids.isEmpty else {
            call.resolve(["ok": false])
            return
        }
        let erfolge = ids.map { id -> GKAchievement in
            let erfolg = GKAchievement(identifier: id)
            erfolg.percentComplete = 100
            erfolg.showsCompletionBanner = true
            return erfolg
        }
        GKAchievement.report(erfolge) { error in
            call.resolve(["ok": error == nil])
        }
    }

    @objc public func show(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            guard GKLocalPlayer.local.isAuthenticated, let eltern = self.bridge?.viewController else {
                call.resolve(["ok": false])
                return
            }
            let ansicht = GKGameCenterViewController(state: .default)
            ansicht.gameCenterDelegate = self
            eltern.present(ansicht, animated: true)
            call.resolve(["ok": true])
        }
    }

    public func gameCenterViewControllerDidFinish(_ gameCenterViewController: GKGameCenterViewController) {
        gameCenterViewController.dismiss(animated: true)
    }
}
