import qrcode
data = "https://arcomputerinstitute.in/registration.php"
img=qrcode.make(data)
img.save("Admision Form.png")
