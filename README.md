# Maya-Stretchy-Limb
Video Demo
https://youtu.be/L9r95cvHA_o?si=HB5gR8_I86v-fzsT
## Description
This script will add the ability to add squash and stretch to a rigged ik limb and maintain volume of the mesh.

## IMPORTANT NOTES
- As of now, the 'Select Start' and 'Select End' buttons are not finished,
  so you if your joints are not named 'joint1' and 'joint2', you will have to change them manually.
- if your rig is already named 'L_shoulder_ik_JNT' or 'L_wrist_ik_JNT', this code will not work,
- You can go into the code and replace 'joint1' and 'joint2' with the names of your choosing as long as it is consistent.

## How to use
-Make sure you have skinned the mesh to your skeleton beforehand to assure squash and stretch is functional
-and make sure you have an IK Control curve in place.
1. run the script through the python editor in Autodesk Maya. A pop up window will appear
2. click 'create IKH' to create an IK handle
3. click 'create measure' to add a measuring tool
4. click 'connect nodes', this will create math nodes in the node editor that will scale the skeleton for STRETCHING
5. the last button will add SQUASH capabilities to the skeleton

