//! CADWaraq CI: screenshots of the Arabic interface with an Arabic drawing open.
//! Runs only with `WARAQ_SHOTS` (output folder) and `WARAQ_DRAWING` (a .dxf) set.
use cadcraft_engine::Session;
use cadcraft_ui_egui::{CadApp, Services};
use egui::vec2;
use egui_kittest::Harness;
use serde_json::json;

#[test]
fn arabic_interface_screenshots() {
    let (Some(out), Some(drawing)) = (std::env::var_os("WARAQ_SHOTS"), std::env::var("WARAQ_DRAWING").ok()) else { return };
    let out = std::path::PathBuf::from(out);
    std::fs::create_dir_all(&out).unwrap();
    for language in ["ar", "en"] {
        let mut app = CadApp::new(Session::new(), Services::default());
        app.ui.in_window_menu = true;
        app.session.execute("open", &json!({ "path": drawing })).unwrap();
        app.run("ui.language", json!({ "lang": language })).unwrap();
        let mut h = Harness::builder()
            .wgpu()
            .with_context_setup(cadcraft_ui_egui::framework::install_headless)
            .with_size(vec2(1600.0, 950.0))
            .build_ui_state(
                |ui, app: &mut CadApp| {
                    app.logic(ui.ctx());
                    app.ui(ui);
                },
                app,
            );
        h.run_steps(8);
        assert_eq!(h.state().language(), language);
        h.render().unwrap().save(out.join(format!("ui-{language}-main.png"))).unwrap();
        for dialog in ["about", "options", "dsettings", "units"] {
            h.state_mut().ui.dialog = Some(dialog.into());
            h.run_steps(6);
            h.render().unwrap().save(out.join(format!("ui-{language}-{dialog}.png"))).unwrap();
            h.state_mut().ui.dialog = None;
            h.run_steps(3);
        }
    }
}
