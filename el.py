import pandas as pd
from math import sqrt, atan, degrees

arraez = pd.read_csv('savant_data.csv')

arraez['count'] = arraez['balls'].astype(str) + '-' + arraez['strikes'].astype(str)
arraez['pfx_z_inches'] = arraez['pfx_z'] * 12
arraez['pfx_x_inches'] = arraez['pfx_x'] * -12
arraez['pitch_name'] = arraez['pitch_name'].str.replace('4-Seam Fastball', 'Four-seam')
arraez['plate_x_pitcher'] = -arraez['plate_x'] # Pitcher perspective for Pitch break

# whiffs and swings columns
whiff_descriptions = ['swinging_strike', 'swinging_strike_blocked', 'foul_tip']
swing_descriptions = ['swinging_strike', 'swinging_strike_blocked', 'foul', 'hit_into_play', 'foul_tip']
at_bats_descriptions = ['single', 'double', 'triple', 'home_run', 'field_out', 'strikeout', 'force_out', 'grounded_into_double_play', 'fielders_choice', 'double_play', 'fielders_choice_out', 'sac_fly']
hits_descriptions = ['single', 'double', 'triple', 'home_run']

arraez['whiffs'] = arraez['description'].apply(lambda x: 1 if x in whiff_descriptions else 0)
arraez['swings'] = arraez['description'].apply(lambda x: 1 if x in swing_descriptions else 0)
#arraez['at_bats'] = arraez['description'].apply(lambda x: 1 if x in at_bats_descriptions else 0)
#arraez['hits'] = arraez['events'].apply(lambda x: 1 if x in hits_descriptions else 0)

arraez['spin_axis'] = arraez['spin_axis'].fillna(0)

#  spin_axis to spin direction
def spin_axis_to_clock(spin_axis):
    # Adjust the angle so that 0° is 6:00 and 180° is 12:00
    spin_axis = (spin_axis  + 180) % 360
    
    hour = int(spin_axis // 30)  
    hour = 12 if hour == 0 else hour  
    
    minutes = int((spin_axis % 30) * 2)  
    
    return f"{hour:02d}:{minutes:02d}"


arraez['spin_direction'] = arraez['spin_axis'].apply(spin_axis_to_clock)



yf_inches = 17 / 12  # Convert to inches (1 feet = 12 inches)
# Vertical Approach Angle:
def calcular_vaa(row):
    vy0 = row['vy0'] 
    vz0 = row['vz0']  
    ay = row['ay']  
    az = row['az']  
    vy_f = -sqrt(vy0**2 - 2 * ay * (50 - yf_inches)) 
    t = (vy_f - vy0) / ay  
    vz_f = vz0 + (az * t) 
    VAA = -degrees(atan(vz_f / vy_f))
    return VAA

def calcular_haa(row):
    vx0 = row['vx0']  
    vy0 = row['vy0']  
    ax = row['ax'] 
    ay = row['ay']  
    vy_f = -sqrt(vy0**2 - 2 * ay * (50 - yf_inches))
    t = (vy_f - vy0) / ay  
    vx_f = vx0 + (ax * t)  
    HAA = -degrees(atan(vx_f / vy_f)) 
    return HAA

# Apply the formula to create the new columns
arraez['vaa'] = arraez.apply(calcular_vaa, axis=1)
arraez['haa'] = arraez.apply(calcular_haa, axis=1)

# Pitch Group:

def classify_pitch_group(pitch_name):
    fastballs = ['Four-seam', 'Sinker', 'Cutter']
    breaking_balls = ['Curveball', 'Knuckle Curve', 'Slider', 'Sweeper', 'Slurve', 'Knuckleball']
    offspeed_balls = ['Changeup', 'Split-Finger', 'Forkball', 'Screwball']
    
    if pitch_name in fastballs:
        return 'Fastballs'
    elif pitch_name in breaking_balls:
        return 'Breaking balls'
    elif pitch_name in offspeed_balls:
        return 'Offspeed balls'
    else:
        return 'Other'

# Apply the classification to create the new column 'pitch_group'
arraez['pitch_group'] = arraez['pitch_name'].apply(classify_pitch_group)

# Launch Angle and Exit velocity:

launch_speed_angle_mapping = {
    1: 'Weak',
    2: 'Topped',
    3: 'Under',
    4: 'Flare/Burner',
    5: 'Solid Contact',
    6: 'Barrel'
}

# Replace the values in the 'launch_speed_angle' column
arraez['launch_speed_angle'] = arraez['launch_speed_angle'].map(launch_speed_angle_mapping)

# Launch angle regroup

def classify_launch_angle(launch_angle):
    if -90 <= launch_angle <= 0:
        return 'Topped'
    elif 1 <= launch_angle <= 7:
        return 'Burner'
    elif 8 <= launch_angle <= 32:
        return 'Sweet Spot'
    elif 33 <= launch_angle <= 39:
        return 'Flare'
    elif 40 <= launch_angle <= 90:
        return 'Under'
    else:
        return 'Other'

# Apply the classification to create the new column 'launch_angle_group'
arraez['launch_angle_group'] = arraez['launch_angle'].apply(classify_launch_angle)
#arraez['attack_zone'] = 'Waste'
#arraez.loc[(arraez['plate_x'].between(-0.558, 0.558)) & (arraez['plate_z'].between(1.833, 3.166)), 'attack_zone'] = 'Heart'
#arraez.loc[(arraez['plate_x'].between(-1.108, 1.108)) & (arraez['plate_z'].between(1.166, 3.833)) & (~arraez['attack_zone'].isin(['Heart'])), 'attack_zone'] = 'Shadow'
#arraez.loc[(arraez['plate_x'].between(-1.666, 1.666)) & (arraez['plate_z'].between(0.5, 4.5)) & (~arraez['attack_zone'].isin(['Heart', 'Shadow'])), 'attack_zone'] = 'Chase'

arraez.drop('pitch_type', axis=1, inplace=True)
# Move the "pitch_name" column to the first position
cols = arraez.columns.tolist()
cols.insert(0, cols.pop(cols.index('pitch_name')))
df = arraez[cols]
# Print the updated DataFrame
df.to_csv('luzardo-2025.csv', index=False)