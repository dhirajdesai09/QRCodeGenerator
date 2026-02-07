import qrcode
from PIL import Image

qr = qrcode.QRCode(
    version= 1,
    error_correction= qrcode.constants.ERROR_CORRECT_M,
    box_size= 8,
    border= 1,
)
qr.add_data("www.linkedin.com/in/dhiraj-desai01")
qr.make(fit=True)
image = qr.make_image(fill="black", back_color="white")
image.save("LinkedinQR.png")