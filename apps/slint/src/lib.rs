slint::slint! {
    import { Button, LineEdit, VerticalBox } from "std-widgets.slint";

    export component MainWindow inherits Window {
        title: "Guess the number";
        preferred-width: 400px;
        preferred-height: 320px;
        in-out property <string> message;
        in-out property <int> attempts;
        callback guess(string);
        callback reset();
        VerticalBox {
            Text { text: root.message; wrap: word-wrap; }
            input := LineEdit { placeholder-text: "Your guess"; input-type: number; }
            Button { text: "Guess"; clicked => { root.guess(input.text); } }
            Text { text: "Attempts: " + root.attempts; }
            Button { text: "New game"; clicked => { input.text = ""; root.reset(); } }
        }
    }
}

use std::cell::Cell;
use std::rc::Rc;

const START: &str = "I picked a number between 1 and 100.";

pub fn run() {
    let ui = MainWindow::new().unwrap();
    let target = Rc::new(Cell::new(fastrand::u32(1..=100)));
    let tries = Rc::new(Cell::new(0));
    ui.set_message(START.into());

    let weak = ui.as_weak();
    let (t, n) = (target.clone(), tries.clone());
    ui.on_guess(move |text| {
        let ui = weak.unwrap();
        match text.trim().parse::<u32>() {
            Ok(v) => {
                n.set(n.get() + 1);
                ui.set_attempts(n.get());
                ui.set_message(
                    if v == t.get() {
                        format!("Correct! It was {}.", t.get())
                    } else if v < t.get() {
                        "Higher".to_string()
                    } else {
                        "Lower".to_string()
                    }
                    .into(),
                );
            }
            Err(_) => ui.set_message("Enter a number.".into()),
        }
    });

    let weak = ui.as_weak();
    ui.on_reset(move || {
        target.set(fastrand::u32(1..=100));
        tries.set(0);
        let ui = weak.unwrap();
        ui.set_attempts(0);
        ui.set_message(START.into());
    });

    ui.run().unwrap();
}

#[cfg(target_os = "android")]
#[unsafe(no_mangle)]
fn android_main(app: slint::android::AndroidApp) {
    slint::android::init(app).unwrap();
    run();
}

#[cfg(target_arch = "wasm32")]
#[wasm_bindgen::prelude::wasm_bindgen(start)]
pub fn start() {
    run();
}
