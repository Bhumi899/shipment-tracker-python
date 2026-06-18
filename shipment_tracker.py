def calculate_cost(packages,weight_per_package,rate_per_kg):
    cost=packages*weight_per_package*rate_per_kg
    return cost
    
destinations=[]
packages=[]
weight_per_packages=[]
costs=[]
total_shipments=int(input("How many shipments are there? "))
for count in range(1,total_shipments+1):
    d=input("Enter the destination: ")
    p=int(input("Enter the packages: "))
    w=float(input("Enter the weight per package: "))
    r=float(input("Enter the rate per kg: "))
    cost=calculate_cost(p,w,r)
    destinations.append(d)
    packages.append(p)
    weight_per_packages.append(w)
    costs.append(cost)

print("========SHIPMENT SUMMARY========")
for count in range(0,total_shipments):
    print("Shipment " + str(count+1) + "; " + destinations[count])
    print("Packages " + str(count+1) + ":" + str(packages[count]))
    print("Total cost : Rs " + str(costs[count]))
    print("Total weight: " + str(weight_per_packages[count] * packages[count]) + "Kg")
    print("============================")

print("Total cost of all shipments: Rs " + str(sum(costs)) ) 
