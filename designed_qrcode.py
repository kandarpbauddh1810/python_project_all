import qrcode # import qrcode module
from PIL import Image # PIL through import image

qr = qrcode.QRCode(version=1,
                   error_correction=qrcode.constants.ERROR_CORRECT_H,
                   box_size=10,
                   border=7)  # use 1 or 2 version also error correction in qrcode also design box size and border
qr.add_data("https://honeybeedigital.com/") # add website link in add_data function in double quote("")
qr.make(fit=True) # using fit to check the condition if true then create it and fit it 
img = qr.make_image(fill_color="green",back_color="white") # make different on your own using colors
img.save("honeybee_webp.png") # save the image of qrcode