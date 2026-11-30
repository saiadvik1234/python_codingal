medical_cuase = input("did you have a medical cause? (y/n): ").strip().upper()


if medical_cuase == 'Y':   
    print("you are allowed")
else:

    atten = int(input("enter attendance of the child"))


    if atten >= 75:
        print("allowed")
    else:
        print("not allowed")