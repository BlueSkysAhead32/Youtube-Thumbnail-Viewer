from PIL import Image, ImageDraw, ImageFont
import os
import pygame
import tkinter as tk
from tkinter import filedialog, simpledialog

#This makes test images 1 and 2
def sidebar_test_maker(template, thumbnail, Videotimestamp):
    white_bg = Image.new("RGBA",(5996, 3223), color = "white")
    blender = Image.new("RGBA",(5996, 3223), color = (0,0,0,0))
    timestampfont = ImageFont.truetype('Pillow/Tests/fonts/arialbd.ttf', size= 37)
    timestamp = ImageDraw.Draw(blender)
    out_thumbnail2 = thumbnail.resize((1014,570))
    white_bg.paste(out_thumbnail2, (4266, 631))
    white_bg.paste(template, (0,0), mask = template)
    if Videotimestamp == None:
        timestamp.rounded_rectangle([(5144, 1105), (5252, 1171)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 4:
        timestamp.rounded_rectangle([(5144, 1105), (5252, 1171)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 5:
        timestamp.rounded_rectangle([(5130, 1105), (5252, 1171)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 7:
        timestamp.rounded_rectangle([(5110, 1105), (5252, 1171)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 8:
        timestamp.rounded_rectangle([(5095, 1105), (5252, 1171)], 15, (0,0,0, 155))
    else:
        Videotimestamp = None
        timestamp.rounded_rectangle([(5144, 1105), (5252, 1171)], 15, (0,0,0, 155))
    output = Image.alpha_composite(white_bg, blender)
    draw = ImageDraw.Draw(output)
    if Videotimestamp != None:
        if len(Videotimestamp) == 4:
            draw.text((5161, 1118), Videotimestamp, font= timestampfont)
        if len(Videotimestamp) == 5:
            draw.text((5147, 1118), Videotimestamp, font= timestampfont)
        if len(Videotimestamp) == 7:
            draw.text((5117, 1118), Videotimestamp, font= timestampfont)
        if len(Videotimestamp) == 8:
            draw.text((5098, 1118), Videotimestamp, font= timestampfont)
    if Videotimestamp == None:
        draw.text((5161, 1118), "5:45", font= timestampfont)
    return output
# This makes test images 3 and 4
def front_page_test_maker(template, thumbnail, Videotimestamp):
    white_bg = Image.new("RGBA",(5996, 3223), color = "white")
    blender = Image.new("RGBA",(5996, 3223), color = (0,0,0,0))
    timestampfont = ImageFont.truetype('Pillow/Tests/fonts/arialbd.ttf', size= 40)
    timestamp = ImageDraw.Draw(blender)
    out_thumbnail2 = thumbnail.resize((1626,914))
    white_bg.paste(out_thumbnail2, (910, 712))
    white_bg.paste(template, (0,0), mask = template)
    if Videotimestamp == None:
        timestamp.rounded_rectangle([(2394,1525), (2502,1593)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 4:
        timestamp.rounded_rectangle([(2394,1525), (2502,1593)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 5:
        timestamp.rounded_rectangle([(2380,1525), (2502,1593)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 7:
        timestamp.rounded_rectangle([(2350,1525), (2502,1593)], 15, (0,0,0, 155))
    elif len(Videotimestamp) == 8:
        timestamp.rounded_rectangle([(2325,1525), (2502,1593)], 15, (0,0,0, 155))
    else:
        Videotimestamp = None
        timestamp.rounded_rectangle([(2394,1525), (2502,1593)], 15, (0,0,0, 155))
    output = Image.alpha_composite(white_bg, blender)
    draw = ImageDraw.Draw(output)
    if Videotimestamp != None:
        if len(Videotimestamp) == 4:
            draw.text((2409, 1535), Videotimestamp, font= timestampfont)
        if len(Videotimestamp) == 5:
            draw.text((2390, 1535), Videotimestamp, font= timestampfont)
        if len(Videotimestamp) == 7:
            draw.text((2360, 1535), Videotimestamp, font= timestampfont)
        if len(Videotimestamp) == 8:
            draw.text((2335, 1535), Videotimestamp, font= timestampfont)
    if Videotimestamp == None:
        draw.text((2409, 1535), "5:45", font= timestampfont)
    return output
#This makes the comparison file while in comparison mode
def file_comparison_maker(C_thumb1, C_thumb2):
    if C_thumb1.height >= C_thumb2.height:
        tallerthumbnail = C_thumb1.height
    if C_thumb1.height < C_thumb2.height:
        tallerthumbnail = C_thumb2.height
    white_bg = Image.new("RGBA", ((C_thumb1.width + C_thumb2.width), (tallerthumbnail)), color= "white")
    white_bg.paste(C_thumb1, (0,0))
    white_bg.paste(C_thumb2, (C_thumb1.width, 0))
    return white_bg
# This shows the image you select
def image_shower(name, select, filetype):
    with (Image.open(f"{name}YTV-V{select}{filetype}")) as img:
        img.show()
#This displays the command bar in the bottom left when you do something your not supposed to
def commandbar_displayer(surface, textstyle, text, time):
    opacity = (255 * (time/20))
    if opacity > 255:
        opacity = 255
    what_happening = textstyle.render(f"{text}", True, (255, 255, 255), wraplength= 600)
    what_happening.set_alpha(opacity)
    surface.blit(what_happening, (10, 575))

def main():
    pygame.init()
    pygame.font.init()
    pygame.display.set_caption("Youtube Thumbnail Viewer")
    windowicon = pygame.image.load("C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\Assets\\PFDA Youtube Thumbnail Viewer Window Icon.png")
    pygame.display.set_icon(windowicon)
    textdisplays = [pygame.font.SysFont('arial', 20), pygame.font.SysFont('arial', 45), pygame.font.SysFont('arial', 17), pygame.font.SysFont('arial', 15), 
                    pygame.font.SysFont('arial', 30), pygame.font.SysFont('arial', 19), pygame.font.SysFont('arial', 25)]
    resolution = (800, 600)
    screen = pygame.display.set_mode(resolution)
    clock = pygame.time.Clock()
    running = True
    testbuttonaccess1 = False
    testbuttonaccess2 = False
    testbuttonaccess3 = False
    fileselectIn = False
    filesbeingconverted = False
    comparefile1In = False
    comparefile2In = False
    VideoTimeammount = ""
    fadeaway1 = 0
    fadeaway2 = 0
    fadeaway3 = 0
    comparemode_on = False
    central_img_path= ""
    compare1_img_path= ""
    compare2_img_path= ""
    templ_img_path = ["C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemplateFiles\\YTVTemplate-1.png", 
                      "C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemplateFiles\\YTVTemplate-2.png",
                      "C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemplateFiles\\YTVTemplate-3.png",
                      "C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemplateFiles\\YTVTemplate-4.png"
                      ]
    tempstorage = "C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemporaryImageStorage"
    #Game Loop starts here
    while running:
        buttonclicked= False
        buttonnumber = None
        mouselocation = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button in (1, 2, 3):
                    click = pygame.Rect((mouselocation[0], mouselocation[1]), (1,1))
                    pygame.draw.rect(screen, "blue", click)
                    #Setting states of specific variables when specific button is clicked
                    if click.colliderect(button[13]) and comparemode_on == True:
                        buttonclicked = True
                        buttonnumber = 13
                        testbuttonaccess3 = False
                        print("FileCompare1 clicked")
                        pass
                    if click.colliderect(button[14]) and comparemode_on == True:
                        buttonclicked = True
                        buttonnumber = 14
                        testbuttonaccess3 = False
                        print("FileCompare2 clicked")
                    if click.colliderect(button[15]) and testbuttonaccess2 == False and testbuttonaccess3 == False:
                        print("ultra blocked")
                        pass
                    elif click.colliderect(button[3]):
                        if comparemode_on == False:
                            buttonclicked= True
                            buttonnumber = 3
                            testbuttonaccess2 = False
                            print("file select")
                            testbuttonaccess1 = True
                    elif click.colliderect(button[4]):
                        print("convert files")
                        print(central_img_path)
                        buttonclicked= True
                        buttonnumber = 4
                    elif click.colliderect(button[5]):
                        print("show image 1")
                        buttonclicked= True
                        buttonnumber = 5
                    elif click.colliderect(button[6]):
                        if comparemode_on == False:
                            print("show image 2")
                            buttonclicked= True
                            buttonnumber = 6
                    elif click.colliderect(button[7]):
                        if comparemode_on == False:
                            print("show image 3")
                            buttonclicked= True
                            buttonnumber = 7
                    elif click.colliderect(button[8]):
                        if comparemode_on == False:
                            print("show image 4")
                            buttonclicked= True
                            buttonnumber = 8
                    elif click.colliderect(button[9]):
                        print("save files")
                        buttonclicked= True
                        buttonnumber = 9
                        testbuttonaccess1 = False
                        testbuttonaccess2 = False
                    elif click.colliderect(button[10]):
                        print("clear all files")
                        buttonclicked= True
                        buttonnumber = 10
                        testbuttonaccess1 = False
                        testbuttonaccess2 = False
                    elif click.colliderect(button[11]):
                        print("Switch to compare mode")
                        buttonclicked= True
                        buttonnumber = 11
                        testbuttonaccess1 = False
                        testbuttonaccess2 = False
                    elif click.colliderect(button[12]):
                        if comparemode_on == True:
                            pass
                        else:
                            print("Insert Timestamp")
                            buttonclicked= True
                            buttonnumber = 12
            if event.type == pygame.QUIT:
                for path in os.scandir(tempstorage):
                    os.remove(path.path)
                    fileselectIn = False
                running = False

        place = 0
        section = 3
        screen.fill((55, 55, 55, 255))
        #Lists that the loops pull from
        #Buttons
        button = [pygame.Rect(( 25, 150), (750, 400)), pygame.Rect((25, 20), (750, 100)), pygame.Rect((350, 150), (100, 400)), pygame.Rect((40, 165), (295, 370)), 
                  pygame.Rect((364, 310), (75, 75)), pygame.Rect((700, 175), (50, 50)), pygame.Rect((700, 275), (50, 50)), pygame.Rect((700 , 375), (50, 50)), 
                  pygame.Rect((700, 475), (50, 50)), pygame.Rect((450, 560), (150, 30)), pygame.Rect((625, 560), (150, 30)), pygame.Rect((400, 70), (170, 40)), 
                  pygame.Rect((590, 70), (170, 40)), pygame.Rect((40, 165), (295, 175)), pygame.Rect((40, 355), (295, 180)), pygame.Rect((570,150), (200, 395))]
        color = [(80, 80, 80, 255), (25, 25, 25, 255), (125, 125, 125, 255), (40, 40, 40), (175, 175, 175), (200, 200, 200), (200, 200, 200), (200, 200, 200), 
                 (200, 200, 200), (235, 235, 235), (235, 235, 235), (20, 20, 20), (20, 20, 20), (40, 40, 40), (40, 40, 40),(80, 80, 80, 255)]
        color2 = [(70, 70, 70), (15, 15, 15), (115, 115, 115), (30, 30, 30), (155, 155, 155), (170, 170, 170), (170, 170, 170), (170, 170, 170), 
                         (170, 170, 170), (175, 175, 175), (175, 175, 175), (10, 10, 10), (10, 10, 10), (30, 30, 30), (30, 30, 30), (80, 80, 80, 255)]
        borderR = [7, 0, 0, 15, 10, 10, 10, 10, 10, 7, 7, 7, 7, 15, 15, 0]
        #Text
        LayoutText = ["The Unofficial Youtube Thumbnail Viewer!", "The Unofficial Youtube Thumbnail Viewer!", "By: Andrew Langan", "Convert", "Save Image(s)", 
                      "Clear Image(s)"]
        TextFormatNumber = [4, 4, 6, 5, 0, 0]
        TextColor = [(0,0,0), (150, 150, 150), (150, 150, 150), (50, 50, 50), (30, 30, 30), (30, 30, 30)]
        TextWraplength = [700, 700, 400, 500, 500, 800]
        TextLocation = [(32, 27), (35, 25),(35, 77), (363, 280), (460, 563), (636, 563)]
        #Assets
        Assetpaths = ["C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\Assets\\PDFA Arrow Asset.png", 
                      "C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\Assets\\PFDA Image Asset.png"]
        AssetScale = [(75, 75), (50, 50)]
        AssetPos = [(364, 310), (700, 175), (700, 275), (700 , 375), (700, 475)]
        AssetClickedPos = [(361, 313), (697, 178), (697, 278), (697 , 378), (697, 478)]
        #Background surfaces
        for number in range(0, 3):
            pygame.draw.rect(screen, color[number], button[number], border_radius= borderR[number])
        #Button surfaces and shadows
        for object in button:
            if place >= 3:
                if comparemode_on == False:
                    if testbuttonaccess1 == False and testbuttonaccess2 == False and place >= 5 and place < 9:
                        pass
                        pygame.draw.rect(screen, color[15], button[15])
                    elif testbuttonaccess1 == True and testbuttonaccess2 == False and place >= 5 and place < 9:
                        pass
                        pygame.draw.rect(screen, color[15], button[15])
                    else:
                        shadow = object.copy()
                        if place < 9 or place == 13 or place == 14:
                            newshadow = shadow.move(-5, 5)
                        if place >= 9 and place != 13 and place != 14:
                            newshadow = shadow.move(-3, 3)
                        if place < 15:
                            if comparemode_on == True: 
                                if place == 3 or place == 6 or place == 7 or place == 8:
                                    pass
                                else:
                                    pygame.draw.rect(screen, color2[place], newshadow, border_radius= borderR[place])
                            else:
                                if place < 13:
                                    pygame.draw.rect(screen, color2[place], newshadow, border_radius= borderR[place])
                elif comparemode_on == True:
                    if testbuttonaccess3 == False and place >= 5 and place < 9:
                        pass
                        pygame.draw.rect(screen, color[15], button[15])
                    else:
                        shadow = object.copy()
                        if place < 9 or place == 13 or place == 14:
                            newshadow = shadow.move(-5, 5)
                        if place >= 9 and place != 13 and place != 14:
                            newshadow = shadow.move(-3, 3)
                        if place < 15:
                            if comparemode_on == True: 
                                if place == 3 or place == 6 or place == 7 or place == 8 or place == 12:
                                    pass
                                else:
                                    pygame.draw.rect(screen, color2[place], newshadow, border_radius= borderR[place])
                            else:
                                if place < 13:
                                    pygame.draw.rect(screen, color2[place], newshadow, border_radius= borderR[place])
            place += 1
        #Button moving when clicked
        for number in range(3, 15):
            if comparemode_on == False and testbuttonaccess1 == False and testbuttonaccess2 == False and section >= 5 and section < 9:
                pass
            elif comparemode_on == False and testbuttonaccess1 == True and testbuttonaccess2 == False and section >= 5 and section < 9:
                pass
            elif comparemode_on == True and testbuttonaccess3 == False and section >= 5 and section <9:
                pass
            else:
                if buttonclicked == True and number == buttonnumber:
                    tempbutton = button[buttonnumber].copy()
                    if place < 9 or place == 13 or place == 14:
                        newpos = tempbutton.move(-5, 5)
                    if place >= 9 and place != 13 or place != 14:
                        newpos = tempbutton.move(-3, 3)
                    if comparemode_on == True:
                        if section == 3 or section == 6 or section == 7 or section == 8 :
                            pass
                        else:
                            pygame.draw.rect(screen, color[number], newpos, border_radius= borderR[number])
                    else:
                        pygame.draw.rect(screen, color[number], newpos, border_radius= borderR[number])
                else:
                    if comparemode_on == True:
                        if section == 3 or section == 6 or section == 7 or section == 8 or section == 12:
                            pass
                        elif section < 15:
                            pygame.draw.rect(screen, color[number], button[number], border_radius= borderR[number])
                    elif section < 13:
                        pygame.draw.rect(screen, color[number], button[number], border_radius= borderR[number])
            section += 1
        #Basic Text display
        for number in range(0,6):
            renderedtext = textdisplays[TextFormatNumber[number]].render(LayoutText[number], True, TextColor[number], wraplength= TextWraplength[number])
            if buttonnumber == 9 and number == 4:
                screen.blit(renderedtext, (457, 566))
            elif buttonnumber == 10 and number == 5:
                screen.blit(renderedtext, (633, 566))
            else:
                screen.blit(renderedtext, TextLocation[number])
        #Asset placer and mover
        buttonbuffer= 4
        for number in range(0, 5):
            if testbuttonaccess2 == True or number == 0 and comparemode_on == False:
                try:
                    asset = pygame.image.load(Assetpaths[number])
                except IndexError as err:
                    if number == 5:
                        return
                    else:
                        asset = pygame.image.load(Assetpaths[-1])
                        newasset = pygame.transform.scale(asset, AssetScale[-1])
                if number > 1:
                    pass
                else:
                    newasset = pygame.transform.scale(asset, AssetScale[number])
                if buttonbuffer == buttonnumber:
                    screen.blit(newasset, AssetClickedPos[number])
                else:
                    screen.blit(newasset, AssetPos[number])
            if comparemode_on == True and number < 2:
                asset = pygame.image.load(Assetpaths[number])
                newasset = pygame.transform.scale(asset, AssetScale[number])
                if number == 1 and testbuttonaccess3 == False:
                    pass
                else:
                    if buttonbuffer == buttonnumber:
                        screen.blit(newasset, AssetClickedPos[number])
                    else:
                        screen.blit(newasset, AssetPos[number])
            buttonbuffer += 1
        #Import button file name display
        if fileselectIn == True:
            if comparemode_on == False:
                if central_img_path == "":
                    pass
                else:
                    display_central_filename = central_img_path.split("/")
                    selectedfilename = textdisplays[0].render(f"File selected: {display_central_filename[-1]}", True, "white", wraplength= 250)
                    if buttonnumber == 3:
                        screen.blit(selectedfilename, (77, 453))
                    else:
                        screen.blit(selectedfilename, (80, 450))
        #Comparison mode Import button file name display
        if comparefile1In == True:
            if comparemode_on == True:
                if compare1_img_path == "":
                    pass
                else:
                    display_compare1_filename = compare1_img_path.split("/")
                    selectedcomp1name = textdisplays[3].render(f"File selected: {display_compare1_filename[-1]}", True, "white", wraplength= 250)
                    if buttonnumber == 13:
                        screen.blit(selectedcomp1name, (57, 183))
                    else:
                        screen.blit(selectedcomp1name, (60, 180))
        
        if comparefile2In == True:
            if comparemode_on == True:
                if compare2_img_path == "":
                    pass
                else:
                    display_compare2_filename = compare2_img_path.split("/")
                    selectedcomp2name = textdisplays[3].render(f"File selected: {display_compare2_filename[-1]}", True, "white", wraplength= 250)
                    if buttonnumber == 14:
                        screen.blit(selectedcomp2name, (57, 373))
                    else:
                        screen.blit(selectedcomp2name, (60, 370))
        #No file in import text displayer for thumbnail and comparison
        if fileselectIn == False:
                if comparemode_on == False:
                    selectfiletext = textdisplays[1].render("Click Here to Insert a .png File!", True, (130, 130, 130), wraplength= 350)
                    if buttonnumber == 3:
                        screen.blit(selectfiletext, (57, 253))
                    else:
                        screen.blit(selectfiletext, (60, 250))

        if comparefile1In == False:
            if comparemode_on == True:
                comparefiletext = textdisplays[4].render("Click Here to Insert a Thumbnail or Test File!", True, (130, 130, 130), wraplength= 250)
                if buttonnumber == 13:
                    screen.blit(comparefiletext, (57, 183))
                else:
                    screen.blit(comparefiletext, (60, 180))

        if comparefile2In == False:
            if comparemode_on == True:
                comparefiletext = textdisplays[4].render("Click Here to Insert a Thumbnail or Test File!", True, (130, 130, 130), wraplength= 250)
                if buttonnumber == 14:
                    screen.blit(comparefiletext, (57, 373))
                else:
                    screen.blit(comparefiletext, (60, 370))
        #Converted image filename displayer
        if filesbeingconverted == True:
            position = 0
            for file in os.scandir("C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemporaryImageStorage"):
                locations = [(455,175), (455, 275), (455, 375), (455, 475)]
                testimagename = textdisplays[2].render(f"{file.name}", True, "white", wraplength = 230)
                screen.blit(testimagename, locations[position])
                position += 1
        #Mode display text switcher
        if comparemode_on == False:
            img_mode_displayer = textdisplays[5].render("Mode: Thumbnail", True, "white", wraplength= 400)
            if buttonnumber == 11:
                screen.blit(img_mode_displayer, (402, 83))
            else:
                screen.blit(img_mode_displayer, (405, 80))

        if comparemode_on == True:
            img_mode_displayer = textdisplays[5].render("Mode: Comparison", True, "white", wraplength= 400)
            if buttonnumber == 11:
                screen.blit(img_mode_displayer, (402, 83))
            else:
                screen.blit(img_mode_displayer, (405, 80))
        #Video time ammount displayer
        if comparemode_on == False:
            VideoTimedisplayammount = VideoTimeammount
            if VideoTimeammount == "":
                VideoTimedisplayammount = "5:45"
            if len(VideoTimeammount) > 8 or len(VideoTimeammount) < 3:
                VideoTimedisplayammount = "5:45"
            customthumbnail_displayer = textdisplays[2].render(f"Thumbnail Time: {VideoTimedisplayammount}", True, "white", wraplength= 150)
            if buttonnumber == 12:
                screen.blit(customthumbnail_displayer, (594, 73))
            else:
                screen.blit(customthumbnail_displayer, (597, 70))
        #Commandbar displayer various messages
        if buttonnumber == 4 and central_img_path != "" and testbuttonaccess1 == True:
            commandbar_displayer(screen, textdisplays[0], "Loading Images...", 25)

        if buttonnumber == 9 and central_img_path != "" and os.listdir("C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemporaryImageStorage") != []:
            commandbar_displayer(screen, textdisplays[0], "Saving Images...", 25)

        if buttonnumber == 4 and compare1_img_path != "" and compare2_img_path != "":
            commandbar_displayer(screen, textdisplays[0], "Loading Comparison Image...", 25)

        if buttonnumber == 9 and compare1_img_path != "" and compare2_img_path != "" and os.listdir("C:\\Users\\drewm\\OneDrive\\Desktop\\PFDAAssignments\\Youtube-Thumbnail-Viewer\\src\\TemporaryImageStorage") != []:
            commandbar_displayer(screen, textdisplays[0], "Saving Comparison Image...", 25)

        if fadeaway1 > 0:
            if fadeaway1 < fadeaway2 or fadeaway1 < fadeaway3:
                fadeaway1 -= 1
                pass
            else:
                commandbar_displayer(screen, textdisplays[0], "Files Cleared!", fadeaway1)
                fadeaway1 -= 1

        if fadeaway2 > 0:
            if fadeaway2 < fadeaway1 or fadeaway2 < fadeaway3:
                fadeaway2 = 0
                pass
            else:
                commandbar_displayer(screen, textdisplays[3], "Incorrect Timestamp Format. Char. Removed or Time reset", fadeaway2)
                fadeaway2 -= 1

        if fadeaway3 > 0:
            if fadeaway3 < fadeaway1 or fadeaway3 < fadeaway2:
                fadeaway3 = 0
            else:
                commandbar_displayer(screen, textdisplays[0], "Error: One or more required files not included.", fadeaway3)
                fadeaway3 -= 1

        pygame.display.flip()
        #file import code
        if buttonnumber == 3:
            for path in os.scandir(tempstorage):
                os.remove(path.path)
            fileinput= tk.Tk()
            fileinput.withdraw()
            filepath = filedialog.askopenfilename(filetypes= [("PNG files", "*.png")])
            fileinput.destroy()
            central_img_path = filepath
            if central_img_path != "":
                fileselectIn = True
            else:
                fileselectIn = False
        #File convert code
        if buttonnumber == 4:
            if comparemode_on == False:
                if central_img_path == "":
                    fadeaway3 = 25
                    pass
                else:
                    ref = 0
                    for file in templ_img_path:
                        ref +=1
                        templname, ext = os.path.splitext(file)
                        draftname, ext = os.path.splitext(central_img_path)
                        newpathname = templname.replace("\\TemplateFiles", "\\TemporaryImageStorage")
                        filename = draftname.split("/")
                        newername = newpathname.replace(f"YTVTemplate-{ref}", filename[-1])
                        with (Image.open(file)) as template, (Image.open(central_img_path)) as thumbnail:
                            if ref <= 2:
                                output = sidebar_test_maker(template, thumbnail, VideoTimeammount)
                                output.save(f"{newername}YTV-V{ref}{ext}")
                            if ref > 2:
                                output = front_page_test_maker(template, thumbnail, VideoTimeammount)
                                output.save(f"{newername}YTV-V{ref}{ext}")
                        testbuttonaccess2 = True
                        filesbeingconverted = True
            if comparemode_on == True:
                if compare1_img_path == "" or compare2_img_path == "":
                    fadeaway3 = 25
                    pass
                else:
                    templname, ext = os.path.splitext(templ_img_path[0])
                    draftname1, ext = os.path.splitext(compare1_img_path)
                    draftname2, ext = os.path.splitext(compare2_img_path)
                    newpathname = templname.replace("\\TemplateFiles", "\\TemporaryImageStorage")
                    filename1 = draftname1.split("/")
                    filename2 = draftname2.split("/")
                    newername = newpathname.replace(f"YTVTemplate-1", f"{filename1[-1]}and{filename2[-1]}compare")
                    with (Image.open(compare1_img_path)) as thumbnailcomp1, (Image.open(compare2_img_path)) as thumbnailcomp2:
                        output = file_comparison_maker(thumbnailcomp1, thumbnailcomp2)
                        output.save(f"{newername}YTV-V1{ext}")
                    testbuttonaccess3 = True
                    filesbeingconverted = True
        #Image shower code
        if buttonnumber in range(5,9):
            part = buttonnumber - 4
            image_shower(newername, part, ext)
        #Image saver code
        if buttonnumber == 9:
            if os.listdir(tempstorage) == []:
                fadeaway3 = 25
                pass
            else:
                fileexport = tk.Tk()
                fileexport.withdraw()
                exportpath = filedialog.askdirectory(title= "wheres the file going")
                fileexport.destroy()
                for path in os.scandir(tempstorage):
                    if exportpath == "":
                        os.remove(path.path)
                        pass
                    else:
                        image_path = path.name
                        finalplace = os.path.join(exportpath, image_path)
                        with Image.open(path.path) as done:
                            done.save(finalplace)
                        os.remove(path.path)
                central_img_path = ""
                compare1_img_path = ""
                compare2_img_path = ""
                testbuttonaccess3 = False
                comparefile1In = False
                comparefile2In = False
                fileselectIn = False
        #Image clearer code
        if buttonnumber == 10:
            for path in os.scandir(tempstorage):
                os.remove(path.path)
            fadeaway1 = 25
            central_img_path = ""
            compare1_img_path = ""
            compare2_img_path = ""
            testbuttonaccess3 = False
            comparefile1In = False
            comparefile2In = False
            fileselectIn = False
        #Compare mode switcher
        if buttonnumber == 11:
            for path in os.scandir(tempstorage):
                os.remove(path.path)
            central_img_path = ""
            compare1_img_path = ""
            compare2_img_path = ""
            testbuttonaccess3 = False
            comparefile1In = False
            comparefile2In = False
            fileselectIn = False
            fadeaway1 = 25
            if comparemode_on == False:
                comparemode_on = True
                pass
            elif comparemode_on == True:
                comparemode_on = False
                pass
        #Custom Video time displayer
        if buttonnumber == 12:
            VideoTimeammountsuggested = simpledialog.askstring("Insert Video Time", "How long is the video (Must be in 00:00:00 format)")
            VideoTimeammount = ""
            if VideoTimeammountsuggested != None:
                for character in VideoTimeammountsuggested:
                    if character == "1" or character == "2" or character == "3" or character == "4" or character == "5" or character == "6":
                        VideoTimeammount += character
                    elif character == "7" or character == "8" or character == "9" or character == ":" or character == "0":
                        VideoTimeammount += character
                    else:
                        if fadeaway2 == 0:
                            fadeaway2 = 25
            if len(VideoTimeammount) > 8 or len(VideoTimeammount) < 4 or len(VideoTimeammount) == 6:
                    fadeaway2 = 25
                    VideoTimeammount = ""
            if len(VideoTimeammount) < 6 and len(VideoTimeammount) > 3:
                if VideoTimeammount[-3] != ":":
                    VideoTimeammount = ""
                    fadeaway2 = 25
            if len(VideoTimeammount) > 6:
                if VideoTimeammount[-6] != ":" or VideoTimeammount[-3] != ":":
                    VideoTimeammount = ""
                    fadeaway2 = 25
            for index, character in enumerate(VideoTimeammount):
                if len(VideoTimeammount) < 6 and character == ":" and index != (len(VideoTimeammount) - 3):
                    VideoTimeammount = ""
                    fadeaway2 = 25
                if len(VideoTimeammount) > 6 and character ==":" and index != (len(VideoTimeammount)-6) and index != (len(VideoTimeammount)-3):
                    VideoTimeammount = ""
                    fadeaway2 = 25
        #Compare1 Button code
        if buttonnumber == 13 and comparemode_on == True:
            for path in os.scandir(tempstorage):
                os.remove(path.path)
            fileinput= tk.Tk()
            fileinput.withdraw()
            compare1path = filedialog.askopenfilename(filetypes= [("PNG files", "*.png")])
            fileinput.destroy()
            compare1_img_path = compare1path
            if compare1_img_path != "":
                comparefile1In = True
            else:
                comparefile1In = False
        #Compare2 Button code
        if buttonnumber == 14 and comparemode_on == True:
            for path in os.scandir(tempstorage):
                os.remove(path.path)
            fileinput= tk.Tk()
            fileinput.withdraw()
            compare2path = filedialog.askopenfilename(filetypes= [("PNG files", "*.png")])
            fileinput.destroy()
            compare2_img_path = compare2path
            if compare2_img_path != "":
                comparefile2In = True
            else:
                comparefile2In = False

        dt = clock.tick(12)

if __name__ == "__main__":
    main()