# Kirjuta Pythoni programm, mis kontrollib kliendi staatust tema kulutuste põhjal.
# Tingimused:
# Kui klient on kulutanud vähemalt 5000 €, siis tema staatus on Platinum.
# Kui klient on kulutanud vähemalt 1000 €, siis staatus on Gold.
# Kui klient on kulutanud vähemalt 500 €, siis staatus on Silver.
# Kui klient on kulutanud vähemalt 100 €, siis staatus on Bronze.
# Kui vähem kui 100 €, siis on ta Tavaline klient.

spent = int(input( "Kui palju raha sa meie juures kulutasid? "))

# """ if spent >= 5000:
#     print("Sinu staatus on Platinum.")
# elif spent >= 1000:
#     print("Sinu staatus on Gold.")
# elif spent >= 500:
#     print("Sinu staatus on Silver.")
# elif spent >= 100:
#     print("Sinu staatus on Bronze.")
# else:
#     print("Sinu staatus on Tavaline klient.") """
    
if spent < 100:
    print("Sinu staatus on Tavaline klient.")
elif spent >= 100 and spent < 500:
    print("Sinu staatus on Bronze.")
elif spent >= 500 and spent < 1000:
    print("Sinu staatus on Silver.")
elif spent >= 1000 and spent < 5000:
    print("Sinu staatus on Gold.")
else:    print("Sinu staatus on Platinum.")


