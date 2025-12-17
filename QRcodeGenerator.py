import qrcode

url=input("Enter the url: ").strip()
name_of_file=input("Enter the name of the file with it's type: ") #eg: img.png
file_path=input("Enter the location of the file where you want it to be saved: ")
file_path=file_path+"\\"+name_of_file

qr=qrcode.QRCode()
qr.add_data(url)
img=qr.make_image()


img.save(file_path)

print("QR code is generated")