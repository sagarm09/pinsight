# PinSight Rev A sourcing notes

Prices were checked on 03-Dec-2026 from India-facing product pages and are recorded in the root `BOM.csv`. Prices, inventory, GST treatment and shipping can change; verify each product and variant at checkout.

## Product links

- ESP32-WROOM-32 DevKit V1, 30-pin CP2102: https://kspelectronics.in/product/esp32-development-board-cp2102-30-pin/
- GY-521 MPU6050: https://techtonics.in/product/gy-521-mpu6050-module-triple-axis-accelerometer-and-gyro-module/
- 0.96-inch SSD1306 I2C OLED: https://probots.co.in/0-96-inch-128-x-64-spi-i2c-4pin-oled-blue-display-module-ssd1306-controller.html
- 6x6x5mm tactile switch: https://www.ktron.in/product/tactile-push-button-switch-6x6x5-mm/
- 5x7cm single-sided perfboard: https://www.ktron.in/product/5x7cm-single-side-prototype-board/
- 40-piece female-to-female jumper set: https://probots.co.in/jumper-wire-female-to-female.html
- USB-A to Micro-USB cable: https://techtonics.in/product/usb-type-a-to-micro-usb-cable-1meter/
- 1x40 male pin header strip: https://techtonics.in/product/berg-strip-male-single-line-1x40-pin-header-pack-of-5/
- 22AWG solid hookup wire, black: https://www.electronicscomp.com/single-strand-hookup-wire-22awg-black-5metre
- 22AWG solid hookup wire, red: https://www.electronicscomp.com/single-strand-hookup-wire-22awg-red-5metre
- 22AWG solid hookup wire, yellow: https://www.electronicscomp.com/single-strand-hookup-wire-22awg-yellow-5metre
- 1.75mm 1kg PLA filament: https://robocraze.com/products/premium-1-75mm-hs-pla-1-kg-3d-printer-filament-cement-grey-colour

## Price calculation

Parts subtotal: ₹2,703.90
Estimated multi-vendor shipping allowance: ₹500.00
Estimated total: ₹3,203.90

The shipping allowance is a budget placeholder, not a live checkout quote. Delivery charge cannot be verified without entering the recipient pin code at each seller's checkout. Replace the allowance with actual shipping before buying and update the CSV totals.

The design assumes two existing Android phones for the camera/map/GPS/display/network host and a regulated 5V USB supply during bench testing. Those user-supplied devices/power sources are not included in the purchase subtotal. Do not connect an unprotected bare battery to the ESP32 board.

The tactile-switch seller has a minimum order of 12; the pair uses four switches and retains eight as spares. The header-strip seller's minimum order is five strips. Each perfboard is cut down after actual board measurements. The 1kg PLA spool is the sold purchase unit; estimate actual print consumption in the slicer before purchase if a smaller quantity can be sourced.
