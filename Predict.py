distance_mi = 7
is_raining = False
has_bike = True
has_car = True
has_ride_share_app = True

if distance_mi <= 0:
    print("Your saying you are walking backwards?")
elif distance_mi == 1:
    print("Just walk man")
elif distance_mi >2:
    if has_bike and not is_raining:
        print("Pull up your strava.")
    elif distance_mi >= 6:
        print("Just ride a car brow your not an athlete.")
    elif has_car and is_raining:
        print("Plays some sad music and Speed on the highway.")
if has_car and distance_mi > 7:
    print("Play some music")

