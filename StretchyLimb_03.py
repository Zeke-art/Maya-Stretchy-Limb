import maya.cmds as cmds

def createIKH():
    cmds.ikHandle( sj='joint1', ee='joint2', sol='ikSCsolver') #creates single chain ik handle
    cmds.parent('ikHandle1', 'wrist_IKH')

def createMeasure():
    shoulder_pos = cmds.xform('joint1', query=True, worldSpace=True, translation=True) #change joint1 to shoulder_JNT
    wrist_pos = cmds.xform('joint2', query=True, worldSpace=True, translation=True) #change joint2 to wrist_JNT
    cmds.distanceDimension(sp=(shoulder_pos), ep=(wrist_pos))
    cmds.parent('locator2', 'wrist_IKH')  #follow the WRIST IK

def connectNodes():
    wrist_pos = cmds.getAttr('joint2.translateX')
    cmds.createNode('divide', n='divide1')
    cmds.setAttr("divide1.input2", (wrist_pos)) #divide by input 1 value
    cmds.connectAttr('distanceDimensionShape1.distance', 'divide1.input1')
    cmds.connectAttr('divide1.output', 'joint1.scale X')

def addSquash():
    wrist_pos = cmds.getAttr('joint2.translateX')
    cmds.createNode('divide', n='divide2')
    cmds.setAttr('divide2.input1', 1)
    cmds.createNode('multiplyDivide', n='multiplyDivide1')
    cmds.setAttr("multiplyDivide1.operation", 3) #sets operation to POWER
    cmds.setAttr("multiplyDivide1.input2", .5, 0, 0)

    cmds.connectAttr('joint1.scale X', 'multiplyDivide1.input1X')
    cmds.connectAttr('multiplyDivide1.outputX', 'divide2.input2')
    cmds.connectAttr('divide2.output', 'joint1.scale Y')
    cmds.connectAttr('divide2.output', 'joint1.scale Z')



#Creating the UI window
def createWin():
    window = cmds.window( title="Long Name", widthHeight=(200, 55), sizeable=True)
    cmds.columnLayout( adjustableColumn=True )

    #buttons
    cmds.button(l='Create IKH', c='createIKH()')
    cmds.button(l='Create measure', c='createMeasure()')
    cmds.button(l='Connect Nodes', c='connectNodes()')
    cmds.button(l='add squash', c='addSquash()')

    
    cmds.setParent( '..' )
    cmds.showWindow( window )

    

createWin()
