import qrcode
import image

qr = qrcode.QRCode(
    version=15,  # 15b meeans the version of the qr code high the number bigger the code image and complicated picture
    box_size=10,  # size of the box where qr code will be displayed
    border=5,  # it is the white part of the image --border in the 4 sides with white colour
)

data = input("Enter the link to genarate qrcode : ")
qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill="black", back_color="white")
img.save("test.png")
