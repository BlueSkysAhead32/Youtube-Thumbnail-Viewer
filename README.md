#  The-Unofficial-Youtube-Thumbnail-Viewer and How it Works
The Unofficial Youtube Thumbnail Viewer Project is an application that takes .png files and pasting them in specific ways to help the user create better thumbnail art for Youtube videos. 

## Creating:

There are two modes for how the images are formatted:

### Thumbnail Mode:
After importing your desired file into the left box and then hitting the middle convert button, 4 thumbnail images are created.
- Youtube sidebar dark mode (YTV-V1)
- Youtube sidebar light mode (YTV-V2)
- Youtube main page dark mode (YTV-V3)
- Youtube main page light mode (YTV-V4)

Clicking on Image viewing button to the left of the file's name temporarily opens the file to be viewed.

The purpose of the mode is to see what the thumbnail looks like to the average viewer while they scroll the app, rather than how the artist sees it inside their drawing program.

### Comparison mode:
After importing a file into each of the two boxes now on the left and again hitting the convert button, one comparison image is created.
- Both Files are next to one another, the top box one to the left and the bottom box to the right

Again, clicking the one image button to the left lets you view the image.

The purpose of this mode is so that you can see thumbnails or thumbnail views you've saved next to one another to see which you like better.

Clicking the top right button labelled "Mode: [the current mode you're in]" changes between the modes.

## Custom Timestamps:
Next to the Mode button, is the Custom Timestamp button. By default, the time is 5:45. 
However, by clicking the button, entering your videos length into the box with ":" seperating every two numbers, and then converting has the video length in the corner of your thumbnail on every image.
Custom Timestamps do not work in comparison mode, because why would you want that? Your comparing two things, not editing them.

## Saving or Clearing:
At the bottom, once all Image files have been generated, you have two options of what to do with the file:
### Save:
- Lets you select an export folder where the Image files will go
### Clearing:
- Deletes the Image files and clears the entire program (minus the custom thumbnail time)

# File Explanation

## Outside Src:
- .vscode is a useless folder that I specifically need because for some reason python won't acknowlege that I have something pip specific installed without it. I don't know why it does this, I just know that it works and Im not gonna touch it
- Assets are the images used inside and outside of the program, like the convert button > and the image view icon. There is also a window icon file and a desktop icon file since I made them
- README.md is the file im typing in right now
- requirements.txt is a list of all the pip specific files needed for this project

## Inside Src:
- Template Files are the images drawn on for creating the thumbnail test images, there the things that are pasted on top of the imported file
- TemporaryImageStorage is where the converted files go between when you generate them and when they are either saved or cleared
- project.py where the magic happens. It's all the code

# Design Considerations

- The button order corresponds to their brightness. Mode and Time are the darkest (since you do them first) and Save and Clear are the lightest (since you do them last)
- I wanted the interface to be greyscale so that the actual images you generate are the only thing on your screen that have color, making them pop more

# Areas of Improvement

In terms of improvement, I can only really think of two things. For one, the actual test images themselves are a little inaccurate. Either due to the quality of the screenshot, or how youtube renders thumbnails, the other thumbnails are pixelated a bit, which isn't something my custom thumbnail immitates. Additionally, some of the timestamp positions are inaccurate. Second, this program is user specific. If I move the folder any where else on my computer, everything breaks, and that also means that others who download the program wont be able to run it unless they individually change the code so that the file locations match where they actually are on the computer. But other than that, I'm super proud of this assignment. It's hard to say that I hate coding when I've invested this much time into this, and now you're making me consider coding as a job or hobby and I will FOREVER hate you for that. Take care, and thank you for a semester.

# Other stuff

## Youtube Link
https://www.youtube.com/watch?v=jBgo8D76yJA 
## Github Link
https://github.com/BlueSkysAhead32/Youtube-Thumbnail-Viewer