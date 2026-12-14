x = input("File Name: ").lower().strip()

a, b, c, d, e, f, g = ".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip"

if a in x:
    print("image/gif")
elif b in x:
    print("image/jpeg")
elif c in x:
     print("image/jpeg")
elif d in x:
     print("image/png")
elif e in x:
     print("application/pdf")
elif f in x:
     print("text/plain")
elif g in x:
     print("application/zip")
else:
     print("application/octet-stream")

