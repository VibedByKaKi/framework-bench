use dioxus::prelude::*;

const START: &str = "I picked a number between 1 and 100.";

fn main() {
    dioxus::launch(App);
}

#[component]
fn App() -> Element {
    let mut target = use_signal(|| fastrand::u32(1..=100));
    let mut tries = use_signal(|| 0u32);
    let mut input = use_signal(String::new);
    let mut msg = use_signal(|| START.to_string());

    rsx! {
        h1 { "Guess the number" }
        p { "{msg}" }
        input {
            r#type: "number",
            value: "{input}",
            oninput: move |e| input.set(e.value()),
        }
        button {
            onclick: move |_| {
                let parsed = input.read().trim().parse::<u32>();
                match parsed {
                    Ok(v) => {
                        tries += 1;
                        let t = target();
                        msg.set(if v == t {
                            format!("Correct! It was {t}.")
                        } else if v < t {
                            "Higher".to_string()
                        } else {
                            "Lower".to_string()
                        });
                    }
                    Err(_) => msg.set("Enter a number.".to_string()),
                }
            },
            "Guess"
        }
        p { "Attempts: {tries}" }
        button {
            onclick: move |_| {
                target.set(fastrand::u32(1..=100));
                tries.set(0);
                input.set(String::new());
                msg.set(START.to_string());
            },
            "New game"
        }
    }
}
