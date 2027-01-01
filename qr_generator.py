import qrcode

data = "https://shashanka07030.github.io/games/"

img = qrcode.make(data)

img.save("myqrcode.png")

print("QR code generated successfully")