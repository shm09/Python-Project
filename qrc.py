import qrcode

while True:
# Data to encode
    data = input("Enter Text Or URL: ")
    filename= input('enter File Name: ')

    qr = qrcode.QRCode(box_size=10,border=4)

    qr.add_data(data)
    
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    
    img.save(f'./image/{filename}.png')