from pygame import *
from random import *
from math import *
from tkinter import *
from tkinter import filedialog

root = Tk()
root.withdraw()




screen = display.set_mode((1200,650))






size = 10 #shape
#Selection Rectangles
screenRect = Rect(0,0,1200,650)
undoRect = Rect(720,5,60,60)
redoRect = Rect(800,5,60,60)
pencilRect = Rect(720,80,60,60)
eraserRect = Rect(800,80,60,60)
canvasRect = Rect(50,80,600,500)
pusheenRect1 = Rect(720,240,60,60)
pusheenRect2 = Rect(800,240,60,60)
pusheenRect3 = Rect(880,240,60,60)
pusheenRect4 = Rect(960,240,60,60)
pusheenRect5 = Rect(1040,240,60,60)
pusheenRect6 = Rect(1120,240,60,60)
colourRect = Rect(1050,420,50,50)
rectangleRect = Rect(800,160,60,60)
rectanglefillRect = Rect(880,160,60,60)
ellipsefillRect = Rect(960,160,60,60)
ellipseRect = Rect(1040,160,60,60)
polygonRect = Rect(1120,160,60,60)
paintRect = Rect(1040,80,60,60)
sprayRect = Rect(1120,80,60,60)
fillRect = Rect(960,80,60,60)
lineRect = Rect(720,160,60,60)
openRect = Rect(1040,5,60,60)
saveRect = Rect(1120,5,60,60)
highlighterRect = Rect(880,80,60,60)
#background colour
screen.fill((181,220,215))
#screen
draw.rect(screen,(255,255,255),canvasRect)

#importing images:
#colour select
colourbox = image.load("paint5.png")#colour picker
colourboxRect=Rect(780,420,250,160)
screen.blit(colourbox, (780,420))

#pencil box
pencil = image.load("pencil.png")
#eraser box
eraser = image.load("eraser.png")
#rectangle box
rectangle = image.load("rectangle.png")
#fill box
fill = image.load("fill.png")
#line box
line = image.load("line.png")
#undo box
undobox = image.load("undo.png")
#redo box
redobox = image.load("redo.png")
#load box
load = image.load("load.png")
#save box
save = image.load("save.png")
#title pic
title = image.load("title.png")
#spray
spray = image.load("spray.png")
#highlighter
highlighter = image.load("highlighter.png")
#paint
paint = image.load("paint.png")
#size
size = image.load("size.png")
#sizedisplay
sizedisplay = image.load("sizedisplay.png")
#polygon
polygon = image.load("polygon.png")

#penciltext
penciltext = image.load("penciltool.png")
#erasertext
erasertext = image.load("erasertool.png")
#paintbuckettext
paintbuckettext = image.load("paintbuckettool.png")
#stickertext
stickertext = image.load("stickertool.png")
#recttext
recttext = image.load("recttool.png")
#filledrecttext
fillrecttext = image.load("fillrecttool.png")
#ellipsetooltext
ellipsetext = image.load("ellipsetool.png")
#filledellipsetext
fillellipsetext = image.load("fillellipsetool.png")
#linetext
linetext = image.load("linetool.png")
#spraypainttext
spraytext = image.load("spraypainttool.png")
#painttext
painttext = image.load("painttool.png")
#polygontext
polytext = image.load("polygontool.png")
#highlightertext
hightext = image.load("highlightertool.png")


#pusheen sticker for box1
pushstick1 = image.load("pusheen1box.png")
#pusheen sticker for box2
pushstick2 = image.load("pusheen2box.png")
#pusheen sticker for box3
pushstick3 = image.load("pusheen3box.png")
#pusheen sticker for box4
pushstick4 = image.load("pusheen4box.png")
#pusheen sticker for box5
pushstick5 = image.load("pusheen5box.png")
#pusheen sticker for box6
pushstick6 = image.load("pusheen6box.png")


#pusheen sticker one
pusheen1 = image.load("push1.png")

#pusheen sticker two
pusheen2 = image.load("push2.png")

#pusheen sticker three
pusheen3 = image.load("push3.png")

#pusheen sticker four
pusheen4 = image.load("push4.png")

#pusheen sticker five
pusheen5 = image.load("push5.png")

#pusheen sticker siz
pusheen6 = image.load("push6.png")

#pusheen title
pushtitle = image.load("titlepush.png")



#title
screen.blit(title,(0,0))
screen.blit(pushtitle,(360,15))

#size
screen.blit(size,(720,300))
screen.blit(sizedisplay,(730,350))





c = 0,0,0#colour defaults to black

font.init()
calibriFont = font.SysFont("Calibri",30)#importing font


#lists for undo and redo
undolist = [screen.subsurface(canvasRect).copy()]#blank canvas in list
redolist = [screen.subsurface(canvasRect).copy()]

#polygon tool
vert = [] #vertices
vrect = [] #rectangle list
start = 0,0

tool = ""
size = 1#size defaults to one
sizenum = "1"

mx,my=0,0 #default colour is black
display.set_caption("Left click on save box to save canvas to file")
tool = "pencil"
running =True
while running:
    click = False
    for e in event.get():
        if e.type == QUIT:
            running = False
        if e.type == MOUSEBUTTONDOWN:#click
            if e.button == 1:#left click
                click = True#if you click click = True
                start = e.pos #starting position
                sx,sy = start#starting coordinates
                back = screen.subsurface(canvasRect).copy()#takes screenshot of canvas
                back1 = screen.copy()#screenshot of screen


                    
            if e.button == 4:#scroll up 

                if size<100:#puts size cap overall of 100
                    size += 1#increases size by one when scroll up
                    sizenum = str(size)

            if e.button == 5: #scroll down
                if size>1:#can't have a size less than 1
                    size -= 1#decreases size by 1 everytime
                    sizenum = str(size)#converts int to string to blit
                #polygon tool
            if e.type == MOUSEBUTTONDOWN and canvasRect.collidepoint(mx,my):
                if tool == "polygon" and (sx,sy) not in vert:#ensure there's no doubling
                    screen.set_clip(canvasRect)#only draw on canvas
                    vert.append((sx,sy))#adds points to a list
                    #drawing rectangels for
                    for v in vert:#all the vertices in the list
                        #draws rectangle at everypoint 
                        polrect = draw.rect(screen,c,(v[0],v[1],5,5))#draw a 5x5 rectangle at each vertex
                        vrect.append(polrect)#adds rectangles to a list
                    for i in range (0,len(vert)-1):#draws lines in between the rectangles
                        if len(vert)>1:#only if there are more than two points
                            draw.line(screen,c,(vert[i]),(vert[i+1]),2)#draw a line between pairs of vertices
                    screen.set_clip(None)#turn clipping off
                    
            #undo/redo tool
        if e.type == MOUSEBUTTONUP:
            if e.button == 1 and canvasRect.collidepoint(mx,my): #left lick down and mouse position within canvas
                back = screen.subsurface(canvasRect).copy()
                #everytime mouse button is lifted takes a photo of the canvas and
                #adds it to and undo list
                undolist.append(back)
                redolist = []#prevents user from redoing after only drawing

                
    mb = mouse.get_pressed()
    omx,omy = mx,my#original position
    mx,my = mouse.get_pos()#mouse position



    #Drawing the select boxes
    draw.rect(screen,(255,255,255),pencilRect)
    draw.rect(screen,(103,55,33),pencilRect,2)
    draw.rect(screen,(255,255,255),eraserRect)
    draw.rect(screen,(103,55,33),eraserRect,2)
    draw.rect(screen,c,colourRect)#sets default colour to black
    draw.rect(screen,(103,55,33), colourRect,2)
    draw.rect(screen,(255,255,255),pusheenRect1)
    draw.rect(screen,(103,55,33),pusheenRect1, 2)
    draw.rect(screen,(255,255,255),pusheenRect2)
    draw.rect(screen,(103,55,33),pusheenRect2, 2)
    draw.rect(screen,(255,255,255),pusheenRect3)
    draw.rect(screen,(103,55,33), pusheenRect3,2)
    draw.rect(screen,(255,255,255),pusheenRect4)
    draw.rect(screen,(103,55,33), pusheenRect4,2)
    draw.rect(screen,(255,255,255),pusheenRect5)
    draw.rect(screen,(103,55,33), pusheenRect5,2)
    draw.rect(screen,(255,255,255),pusheenRect6)
    draw.rect(screen,(103,55,33), pusheenRect6,2)
    draw.rect(screen,(255,255,255),rectangleRect)
    draw.rect(screen,(103,55,33), rectangleRect,2)
    draw.rect(screen,(255,255,255),rectanglefillRect)
    draw.rect(screen,(103,55,33),rectanglefillRect,2)
    draw.rect(screen,(255,255,255), fillRect)
    draw.rect(screen,(103,55,33), fillRect,2)
    draw.rect(screen,(255,255,255),lineRect)
    draw.rect(screen,(103,55,33), lineRect,2)
    draw.rect(screen,(255,255,255),ellipsefillRect)
    draw.rect(screen,(103,55,33), ellipsefillRect,2)
    draw.rect(screen,(255,255,255),ellipseRect)
    draw.rect(screen,(103,55,33), ellipseRect,2)
    draw.rect(screen,(255,255,255),polygonRect)
    draw.rect(screen,(103,55,33), polygonRect,2)
    draw.rect(screen,(255,255,255),undoRect)
    draw.rect(screen,(103,55,33), undoRect,2)
    draw.rect(screen,(255,255,255),redoRect)
    draw.rect(screen,(103,55,33), redoRect,2)
    draw.rect(screen,(255,255,255),saveRect)
    draw.rect(screen,(103,55,33), saveRect,2)
    draw.rect(screen,(255,255,255),openRect)
    draw.rect(screen,(103,55,33), openRect,2)
    draw.rect(screen,(255,255,255),highlighterRect)
    draw.rect(screen,(103,55,33), highlighterRect,2)
    draw.rect(screen,(255,255,255),paintRect)
    draw.rect(screen,(103,55,33), paintRect,2)
    draw.rect(screen,(255,255,255),sprayRect)
    draw.rect(screen,(103,55,33), sprayRect,2)
    
    #image input/blit
    screen.blit(rectangle,(803,161))
    draw.rect(screen,(111,111,111),(885,175,50,25))
    draw.ellipse(screen,(111,111,111),(965,175,50,25))
    draw.ellipse(screen,(111,111,111),(1045,175,50,25),2)
    screen.blit(pencil,(723,81))
    screen.blit(eraser,(800,80))
    screen.blit(pushstick1,(725,240))
    screen.blit(pushstick2,(804,240))
    screen.blit(pushstick3,(883,240))
    screen.blit(pushstick4,(962,242))
    screen.blit(pushstick5,(1044,242))
    screen.blit(pushstick6, (1112,240))
    screen.blit(fill,(963,82))
    screen.blit(line,(722,162))
    screen.blit(undobox,(722,6))
    screen.blit(redobox,(802,6))
    screen.blit(load,(1042,6))
    screen.blit(save,(1126,9))
    screen.blit(spray,(1122,81))
    screen.blit(highlighter,(885,85))
    screen.blit(polygon,(1120,160))
    screen.blit(paint,(1046,85))


    #coordinates of mouse
    if canvasRect.collidepoint(mx,my):
        draw.rect(screen, (181,220,215), (490,0,160,70))
        txtPic = calibriFont.render("%d,%d" % (mx,my), True, (103,55,33))#displays mouse coordinates
        screen.blit(txtPic,(490,40))
    else:#doesn't display if mouse is off of the canvas
        draw.rect(screen, (181,220,215), (490,0,160,70))

    #size
        #displays the size of tools using numbers
    if screenRect.collidepoint(mx,my):
        draw.rect(screen,(181,220,215), (800,350,60,60))
        sizePic = calibriFont.render(sizenum,True, (103,55,33))#displays the brush size
        screen.blit(sizePic,(800,360))#blit the size onto screen





    # Select tool
    if mb[0]:
        #pencil
        if pencilRect.collidepoint(mx,my):#if mouse clicks on given rectangle
            draw.rect(screen,(255,255,0),pencilRect,2)#selecting pencil
            tool = "pencil"#changes tool
        #eraser
        if eraserRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),eraserRect,2)
            tool = "eraser"
        #rectangle
        if rectangleRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),rectangleRect,2)
            tool = "rectangle"
        #filled rectangle
        if rectanglefillRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0), rectanglefillRect,2)
            tool = "rectanglefill"
        #fill bucket
        if fillRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),fillRect,2)
            tool = "fill"
        #line 
        if lineRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),lineRect,2)
            tool = "line"
        #filled ellipse
        if ellipsefillRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),ellipsefillRect,2)
            tool = "ellipsefill"
        #ellipse
        if ellipseRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),ellipseRect,2)
            tool = "ellipse"
        #highlighter   
        if highlighterRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),highlighterRect,2)
            tool = "highlighter"
        #pusheen sticker 1  
        if pusheenRect1.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),pusheenRect1,2)
            tool = "pushstick1"
        #pusheen sticker 2   
        if pusheenRect2.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),pusheenRect2,2)
            tool = "pushstick2"
        #pusheen sticker 3   
        if pusheenRect3.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),pusheenRect3,2)
            tool = "pushstick3"
        #pusheen sticker 4
        if pusheenRect4.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),pusheenRect4,2)
            tool = "pushstick4"
        #pusheen sticker 5
        if pusheenRect5.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),pusheenRect5,2)
            tool = "pushstick5"
        #pusheen sticker 6
        if pusheenRect6.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),pusheenRect6,2)
            tool = "pushstick6"
        #paint
        if paintRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),paintRect,2)
            tool = "paint"
        #spraypaint
        if sprayRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0),sprayRect,2)
            tool = "spray"
        #polygon
        if polygonRect.collidepoint(mx,my):
            draw.rect(screen,(255,255,0), polygonRect,2)
            tool = "polygon"
        #colour select
        if colourboxRect.collidepoint(mx,my):#selecting colour
            draw.rect(screen,c,colourRect)
            c = screen.get_at((mx,my))#gets colour based on mouse position
            draw.rect(screen,(255,255,0),colourRect,2)
        

         #drawing/using tools
        if canvasRect.collidepoint(mx,my):#only draws in canvas
            screen.set_clip(canvasRect)
            if tool == "pencil":
                #finds distance between two points and draws circles in between
                distance = dist((omx,omy),(mx,my))#distance between old mouse position and current
                for i in range(int(distance)):
                    sx = int(i*(mx-omx)/distance + omx)#the x coordinate of all points in between
                    sy = int(i*(my-omy)/distance + omy)#the y coordinate of all points in between
                    draw.circle(screen,c,(sx,sy),size)#draws a circle at every point

            if tool == "eraser":
                distance = dist((omx,omy),(mx,my))
                for i in range(int(distance)):
                    sx = int(i*(mx-omx)/distance + omx)
                    sy = int(i*(my-omy)/distance + omy)
                    draw.circle(screen,(255,255,255),(sx,sy),size*5)

            if tool == "paint":
                distance = dist((omx,omy),(mx,my))#distance between old mouse position and current
                for i in range(int(distance)):
                    sx = int(i*(mx-omx)/distance + omx)
                    sy = int(i*(my-omy)/distance + omy)
                    draw.circle(screen,c,(sx,sy),size*5)
            if tool =="highlighter":
                if mb[0] ==1:
                    cover = Surface((50,50)).convert()#creates new surface
                    cover.set_alpha(5)#lowers the opacity
                    cover.fill((255,0,255))
                    cover.set_colorkey((255,0,255))
                    distance = dist((omx,omy),(mx,my))
                for i in range(int(distance)):
                    sx = int(i*(mx-omx)/distance + omx)
                    sy = int(i*(my-omy)/distance + omy)
                    draw.circle(cover,c,(25,25),size*10)
                    screen.blit(cover,(sx-25,sy-25))
                    
                            

                            

            if tool == "fill":
                screen.fill(c)#fills screen with selected colour
            if tool == "pushstick1":
                screen.blit(back1,(0,0))#allows click and drag
                screen.blit(pusheen1,(mx-50,my-60))

            if tool == "pushstick2":
                screen.blit(back1,(0,0))
                screen.blit(pusheen2,(mx-50,my-60))
                
            if tool == "pushstick3":
                screen.blit(back1,(0,0))
                screen.blit(pusheen3,(mx-50,my-60))
            if tool == "pushstick4":
                screen.blit(back1,(0,0))
                screen.blit(pusheen4,(mx-50,my-60))
            if tool == "pushstick5":
                screen.blit(back1,(0,0))
                screen.blit(pusheen5,(mx-50,my-60))
            if tool == "pushstick6":
                screen.blit(back1,(0,0))
                screen.blit(pusheen6,(mx-50,my-60))                

                
            if tool == "rectangle":
                if mb[0]==1:
                    screen.blit(back, canvasRect)
                    rec = Rect(sx,sy,(mx-sx),(my-sy))
                    #normalizes negative numbers and allows rectangle to be drawn
                    #in all directions
                    rec.normalize()
                    draw.rect(screen,c,rec,2)#draw unfilled rectangle
                        
            if tool == "rectanglefill":
                if mb[0] == 1:
                    screen.blit(back, canvasRect)
                    rec = Rect(sx,sy,(mx-sx),(my-sy))
                    rec.normalize()
                    draw.rect(screen,c,rec)
                        
            if tool == "ellipsefill":
                if mb[0] == 1:
                    screen.blit(back, canvasRect)
                    ell = Rect(sx,sy,(mx-sx),(my-sy))
                    ell.normalize()
                    draw.ellipse(screen,c,ell)

            if tool == "ellipse":
                if mb[0] == 1:
                    screen.blit(back, canvasRect)
                    ell = Rect(sx,sy,(mx-sx),(my-sy))
                    ell.normalize()
                    draw.ellipse(screen,c,ell,2)                    
            if tool == "line":
                if mb[0]==1:
                    screen.blit(back, canvasRect)
                    draw.line(screen, c, start,(mx,my), size)
            if tool == "spray":
                for i in range(20): #controls amount of circles drawn at a time
                    rad = randint(1,2)#randomizes the size of the circles
                    x = randint(mx-size*3,mx+size*3)#random x value within the length of diameter
                    y = randint(my-size*3,my+size*3)#random y value within the length of diameter
                    if dist((mx,my),(x,y))<size*3:#checks to see if the dist between point and mouse is
                                                  #consistent and makes a circle
                        draw.circle(screen,c,(x,y),rad)
                        time.wait(1)#slows down the process

            if tool == "polygon":
                #if user clicks on original rectangle
                if click and vrect[0].collidepoint(mx,my):
                    if len(vert)>2:#if there are more than 2 points
                        draw.polygon(screen,c,vert)#draw filled polygon with points in the list
                        vert = []#clears list for next polygon
                        vrect = []#clears list for next polygon


            
                
                
                

                    
                  


            screen.set_clip(None)# Turn clipping off, so we can highlight tools


    if undoRect.collidepoint(mx,my):
        
        if click:
            draw.rect(screen,(255,255,0),undoRect,2)
            redolist.append(undolist[-1])#adds last image in the list to redolist
            if len(undolist)>1:#only deletes if there are more than 0 terms in list
                del undolist[-1]#deletes image
                screen.blit(undolist[-1],canvasRect)#displays the last image in the list

    if redoRect.collidepoint(mx,my):
        if click and len(redolist)>0:#if redo is clicked and length of redo list is longer than one
            draw.rect(screen,(255,255,0),redoRect,2)#lights up the select box
            undolist.append(redolist.pop())#removes last item from the list and adds it to undolist
            screen.blit(undolist[-1],canvasRect)#displays the last thing from the undolist

    if click:
        if openRect.collidepoint(mx,my):
            result = filedialog.askopenfilename(filetypes = [("Picture files", "*.png;*.jpg")])#asks for the name of the file
            pic = image.load(result)#opens the image
            draw.rect(screen,(255,255,255), canvasRect)#clears the canvas
            screen.set_clip(canvasRect)#makes it so that the image won't go over the canvas
            screen.blit(pic,(50,80))#prints image
            screenshot = screen.subsurface(canvasRect).copy()#takes screenshot
            undolist.append(screenshot)#adds screenshot to the undolist
            screen.set_clip(None)
        elif saveRect.collidepoint(mx,my):
            result = filedialog.asksaveasfilename()#name the file
            if "." not in result:#if there's no file type automatically add .png to make it a png
                result += ".png"
            sav = screen.subsurface(canvasRect)#take screenshot of canvas
            image.save(sav,result)#save image
            display.set_caption("Left click on save box to save canvas to file-Saved")
        
    
        #selected tool's border changes colour and gives instructions 
    if tool == "pencil":
        draw.rect(screen,(255,255,0),pencilRect,2)
        screen.blit(penciltext,(30,580))#displays text instructions below the canvas
    if tool == "eraser":
        draw.rect(screen,(255,255,0),eraserRect,2)
        screen.blit(erasertext,(30,580))
    if tool == "fill":
        draw.rect(screen,(255,255,0),fillRect,2)
        screen.blit(paintbuckettext, (30,580))
    if tool == "rectangle":
        draw.rect(screen,(255,255,0),rectangleRect,2)
        screen.blit(recttext,(30,580))
    if tool == "rectanglefill":
        draw.rect(screen,(255,255,0),rectanglefillRect,2)
        screen.blit(fillrecttext,(30,580))
    if tool == "line":
        draw.rect(screen, (255,255,0), lineRect,2)
        screen.blit(linetext,(30,580))
    if tool == "ellipsefill":
        draw.rect(screen, (255,255,0), ellipsefillRect,2)
        screen.blit(fillellipsetext, (30,580))
    if tool == "ellipse":
        draw.rect(screen, (255,255,0), ellipseRect,2)
        screen.blit(ellipsetext,(30,580))
    if tool == "highlighter":
        screen.blit(hightext,(30,580))
        draw.rect(screen,(255,255,0), highlighterRect,2)
    if tool == "paint":
        draw.rect(screen,(255,255,0), paintRect,2)
        screen.blit(painttext,(30,580))
    if tool == "spray":
        draw.rect(screen,(255,255,0), sprayRect,2)
        screen.blit(spraytext,(30,580))
    if tool == "polygon":
        screen.blit(polytext,(30,580))
        draw.rect(screen,(255,255,0), polygonRect,2)
    if tool == "pushstick1":
        draw.rect(screen,(255,255,0),pusheenRect1,2)
        screen.blit(stickertext,(30,580))

    if tool == "pushstick2":
        draw.rect(screen,(255,255,0),pusheenRect2,2)
        screen.blit(stickertext,(30,580)) 
    if tool == "pushstick3":
        draw.rect(screen,(255,255,0),pusheenRect3,2)
        screen.blit(stickertext,(30,580))
    if tool == "pushstick4":
        draw.rect(screen,(255,255,0),pusheenRect4,2)       
        screen.blit(stickertext,(30,600))
    if tool == "pushstick5":
        draw.rect(screen,(255,255,0),pusheenRect5,2)
        screen.blit(stickertext,(30,580))
    if tool == "pushstick6":
        draw.rect(screen,(255,255,0),pusheenRect6,2)  
        screen.blit(stickertext,(30,580))

            
    
    
    
    display.flip()
quit()
