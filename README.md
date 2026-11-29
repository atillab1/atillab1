<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/uart-dark.svg">
  <img alt="A UART waveform at 115200 baud, 8N1. The bytes spell ATILLA BASUT, then CR and LF." src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/uart-light.svg" width="100%">
</picture>

<p><a href="mailto:atillabasut0@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch1-dark.svg"><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch1-light.svg" width="24.9%" alt="Email"></picture></a><a href="https://www.linkedin.com/in/atilla-basut-8b0258296"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch2-dark.svg"><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch2-light.svg" width="24.9%" alt="LinkedIn"></picture></a><a href="https://atillabasut.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch3-dark.svg"><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch3-light.svg" width="24.9%" alt="Site"></picture></a><a href="https://atillabasut.com/assets/Atilla_Basut_CV_EN.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch4-dark.svg"><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/ch4-light.svg" width="24.9%" alt="CV"></picture></a></p>

`atillabasut0@gmail.com`

I'm a third-year computer engineering student at Erciyes University and I write C for STM32. In the 2025-26 season I coordinated the software unit of the ARFESA rocket team for TEKNOFEST: an STM32 flight computer with FreeRTOS and a Kalman filter. These days I'm going back to the basics without the HAL. CAN is next. I'm looking for an embedded software internship.

**Click an LED.** It opens an issue with the command already typed, in the same `LED2=1` form my [UART firmware](https://github.com/atillab1/stm32f407-custom-drivers/tree/main/STM_Project_001) reads. Press Create and the board changes for everyone. It is a drawing, not live hardware.

<!-- board -->
<p><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/board-9.svg" width="40%" alt="LCD: GPIOD-&gt;ODR = 0x9000"><a href="https://github.com/atillab1/atillab1/issues/new?title=LED2%3D0&amp;body=Press+Create.+The+board+reads+the+title+as+one+UART+line."><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/led2-1.svg" width="14.9%" alt="LED2 is on. Send LED2=0"></a><a href="https://github.com/atillab1/atillab1/issues/new?title=LED4%3D1&amp;body=Press+Create.+The+board+reads+the+title+as+one+UART+line."><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/led4-0.svg" width="14.9%" alt="LED4 is off. Send LED4=1"></a><a href="https://github.com/atillab1/atillab1/issues/new?title=LED3%3D1&amp;body=Press+Create.+The+board+reads+the+title+as+one+UART+line."><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/led3-0.svg" width="14.9%" alt="LED3 is off. Send LED3=1"></a><a href="https://github.com/atillab1/atillab1/issues/new?title=LED1%3D0&amp;body=Press+Create.+The+board+reads+the+title+as+one+UART+line."><img src="https://raw.githubusercontent.com/atillab1/atillab1/main/assets/led1-1.svg" width="14.9%" alt="LED1 is on. Send LED1=0"></a></p>

```
2026-11-29 12:54  RX  LED2=1  atillab1
```
<!-- /board -->

**[stm32f407-custom-drivers](https://github.com/atillab1/stm32f407-custom-drivers)** · GPIO, ADC + DMA, interrupt UART, I2C LCD and software timer drivers for the STM32F4DISCOVERY, plus small timer, SPI, USB and low-power examples. CI builds the firmware on every push.

**[atillabasut.com](https://atillabasut.com/)** · My site is a circuit board. You can drive a rover around it.

Not my code: [embedded-mcp](https://github.com/atillab1/embedded-mcp), [embedded-ai-workspace](https://github.com/atillab1/embedded-ai-workspace) and the drawings and LED script on this page were written by Claude. I set the idea and the scope.

<details>
<summary>How to decode the waveform</summary>

<br>

The line idles high. Each byte is ten bits: one low start bit, eight data bits with the least significant bit first, one high stop bit. The first frame:

```
start   data (LSB first)   stop
  0     1 0 0 0 0 0 1 0     1

1000 0010 reversed is 0100 0001 = 0x41 = 'A'
```

The last two bytes are CR and LF.

</details>
