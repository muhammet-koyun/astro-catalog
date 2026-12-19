import models
import json
catalog=[]

def save_catalog():
    data = []
    for item in catalog:
        data.append(item.to_dict())
    with open("catalog.json", "w") as f:
        json.dump(data, f, indent=4)
def load_catalog():
    try:
        with open("catalog.json", "r") as f:
            data = json.load(f)
            for item in data:
                if item["type"] == "Star":
                    obj = models.Star(
                        item["name"],
                        item["constellation"],
                        item["distance_ly"],
                        item["magnitude"],
                        item["spectral_type"]
                    )
                elif item["type"] == "Planet":
                    obj = models.Planet(
                        item["name"],
                        item["constellation"],
                        item["distance_ly"],
                        item["magnitude"],
                        item["host_star"]
                    )
                catalog.append(obj)
    except FileNotFoundError:
        pass
load_catalog()

while True:
    print("---ASTRO-CATALOG SYSTEM---")
    print("1.Add Star")
    print("2.Add Planet")
    print("3.Show All")
    print("4.Search")
    print("5.Exit")
    choice = input("Choose An Option: ")

    if choice == "1":
        name = input("name: ")
        constellation =input("constellation name:? ")
        while True:
            try:
                distance_ly = float(input("distance_ly:? "))
                magnitude= float(input("magnitude value:? "))
                break
            except ValueError:
                print("Please enter a valid selection ")

        spectral_type= input("spectral_tpye: ?")
        star1=models.Star(name,constellation,distance_ly,magnitude,spectral_type)
        catalog.append(star1)
        save_catalog()
        print("Star Added!")

    elif choice == "2":
        name = input("name:? ")
        constellation= input("constellation name:? ")
        while True:
            try:
                distance_ly= float(input("distance_ly:? "))
                magnitude= float(input("magnitude value:? "))
                break
            except ValueError:
                print("Please enter a valid selection")
        host_star= input("host_star:? ")
        planet1=models.Planet(name,constellation,distance_ly,magnitude,host_star)
        catalog.append(planet1)
        save_catalog()
        print("Planet Add!")

    elif choice == "3":
        if len(catalog)==0:
            print("Catalog empty!")
        else:
            for a in catalog:
                a.show_info()
                print("------------------\n")
    elif choice == "4":
        query = input("Search by name or constellation: ").lower()
        found = False
        for a in catalog:
            if query in a.name.lower() or query in a.constellation.lower():
                a.show_info()
                print("----------------\n")
                found = True
        if not found:
            print("No matching object found!")

    elif choice == "5":
        break

    else:
        print("Invalid option!")

    



