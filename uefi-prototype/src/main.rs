#![no_main]
#![no_std]

use uefi::prelude::*;
use uefi::proto::console::text::Input;

#[entry]
fn main() -> Status {
    uefi::helpers::init().unwrap();

    uefi::system::with_stdout(|stdout| {
        let _ = stdout.clear();
        let _ = stdout.output_string(cstr16!("VANYA OS"));
        let _ = stdout.output_string(cstr16!("\r\nRust UEFI prototype\r\n\r\n"));
        let _ = stdout.output_string(cstr16!("Boot successful.\r\n"));
        let _ = stdout.output_string(cstr16!("Press any key to continue...\r\n"));
    });

    if let Ok(handle) = uefi::boot::get_handle_for_protocol::<Input>() {
        if let Ok(input) = uefi::boot::open_protocol_exclusive::<Input>(handle) {
            if let Some(event) = input.wait_for_key_event() {
                let _ = uefi::boot::wait_for_event(&mut [event]);
            }
        }
    }

    uefi::system::with_stdout(|stdout| {
        let _ = stdout.output_string(cstr16!("\r\nKey detected. VANYA OS is ready.\r\n"));
    });

    Status::SUCCESS
}
