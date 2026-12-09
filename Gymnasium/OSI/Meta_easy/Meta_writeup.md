# [Cyber Skyline Plus - Gymnasium] : Meta

## Challenge
Test your abilities to extract metadata.

_Q1 - 10 points_

When was the image created? Round down to the nearest minute
	
_Q2 - 10 points_

What are the dimensions of the image? (ex: 800x600)
	
_Q3 - 10 points_

What is the make of the camera that took the picture?
	
_Q4 - 10 points_

What is the model of the camera that took the picture?
	
_Q5 - 10 points_

What is the exposure time for the picture? (ex: 1/200)
	
_Q6 - 20 points_

What are the GPS coordinates where the was the picture taken? (Any standard format is acceptable)

[Download File](files/Meta.jpg)

![Image file of challenge](files/Meta.jpg)

## Status
**Completed!**

![Super Mario RPG defeated enemy](images/slayed.gif)

## Approach
Not all files have embedded metadata (data about data) but often times an image file such as the one above will contain some such as when the file was created, what the resolution is, and things like that.

There are many online tools that can accomplish this but I like using the one that comes with Kali Linux called `exiftool`. To use it, just type `exiftool <name_of_file>`. For example:
```bash
$ exiftool Meta.jpg
```

That gives us (truncated results):
```bash
ExifTool Version Number         : 13.55
File Name                       : Meta.jpg
Directory                       : .
File Size                       : 565 kB
File Modification Date/Time     : 2026:12:08 18:40:04-05:00
File Access Date/Time           : 2026:12:08 18:40:04-05:00
File Inode Change Date/Time     : 2026:12:08 18:40:04-05:00
File Permissions                : -rw-rw-r--
File Type                       : JPEG
File Type Extension             : jpg
MIME Type                       : image/jpeg
JFIF Version                    : 1.01
X Resolution                    : 240
Displayed Units X               : inches
Y Resolution                    : 240
Displayed Units Y               : inches
Current IPTC Digest             : 5fa79d1af8c03f3e490743296a833b24
Application Record Version      : 2
Copyright Notice                : NO CODE EXECUTION ALLOWED HERE
Photoshop Thumbnail             : (Binary data 9828 bytes, use -b option to extract)
IPTC Digest                     : ff17a6db579e22d18220c2a88dd5833d

...
```

Yeah, that's a lot of metadata! Now let's take a look at the challenge questions.

**Q1** _When was the image created? Round down to the nearest minute_

We should always on the lookout for more efficient solutions because we might encounter similar ones in the future where there's 10x more metadata and looking through it line by line might not feasible.

For me, using the `grep` tool from the Linux command line is a good way to do this. Since we're asked to find out when the image was created, let's see what would happen if we did a `grep` search for the word `creat`:

```bash
$ xiftool Meta.jpg | grep -i creat
Create Date                     : 2015:05:15 02:14:22
Profile Creator                 : Hewlett-Packard
```

Here, the `-i` option for the command means we want to search for the word `creat` but be case insensitive. Or stated another way, we want grep to find the word `creat` regardless of how it appears in the output. So `CREAT`, `cReaT`, etc... would all be searched for.

So why `creat` and not `create`? We want the search term or phrase to get general enough that it captures all possible answers. The metadata entry could have been `Creation Date` and if we used `create` we would have missed it. Sure, it brought in more inform than we needed but it's easy to see that `Profile Creator` is definitely not the answer to the challenge question.

Putting in `2015-05-15 02:14` for the answer of Q1 tells us we're correct.

**Q2** _What are the dimensions of the image? (ex: 800x600)_

This one is a little trickier if you're not familiar with image resolution. If you used the `exiftool` to search for `resolution` you'd get:

```bash
$ exiftool Meta.jpg | grep -i resolution
X Resolution                    : 240
Y Resolution                    : 240
Resolution Unit                 : inches
```

But the image isn't `240x240` and you can tell this by looking at the image. It's a little bit longer than it is tall. Doing a web search shows that the X and Y resolution information is the value for the pixels/inch. Since in most every case you'll run into in the modern computing era involves square pixels, those values make sense!

So we're going to need to dig into it a bit more. What if, instead of finding another word that means the same as resolution, we use words describing the dimensions of the image. From our previous attempt we can see that it tends to divide information into two dimensions (X and Y pixels/inch). Let's try `height` and `width`:

```bash
$ exiftool Meta.jpg | grep -i height    
Exif Image Height               : 1080
Image Height                    : 768

$ exiftool Meta.jpg | grep -i width 
Exif Image Width                : 1620
Image Width                     : 1024
```

We get a little more information but which field is it, `Exif Image...` or `Image ...`? Doing another web search shows that `Exif Image Width/Height` is the meta data of the original image not what it currently is. It could have been resized for the challenge. 

So, putting in `1024x768` for the answer of Q2 tells us we're correct.

**Q3** _What is the make of the camera that took the picture?_

Using the technique from Q1, we can write out the `exiftool` command like this:

```bash
$ exiftool Meta.jpg | grep -i make
Make                            : Apple
```

And putting in `Apple` for the answer of Q3 tells us we're correct.

**Q4** _What is the model of the camera that took the picture?_

Again, using the technique we just used we can write out the `exiftool` command like this:

```bash
$ exiftool Meta.jpg | grep -i model
Camera Model Name               : Apple iPhone 5
Device Model                    : sRGB
Device Model Desc               : IEC 61966-2.1 Default RGB colour space - sRGB
```

And putting in `iPhone 5` for the answer of Q4 tells us we're correct.

**Q5** _What is the exposure time for the picture? (ex: 1/200)_

For this next one, we'll use the word `exposure` with `grep`:

```bash
$ exiftool Meta.jpg | grep -i exposure
Exposure Time                   : 1/640
```

**Q6** _What are the GPS coordinates where the was the picture taken? (Any standard format is acceptable)_

We'll use the word `exposure` with `grep` for this final question:

```bash
$ exiftool Meta.jpg | grep -i gps
GPS Latitude Ref                : North
GPS Longitude Ref               : East
GPS Latitude                    : 39 deg 52' 30.00" N
GPS Longitude                   : 20 deg 0' 36.00" E
GPS Position                    : 39 deg 52' 30.00" N, 20 deg 0' 36.00" E
```

Putting in `39.875° N, 20.010° E` for the answer after converting the `Latitude` and `Longitude` values works too.

## Summary
1.  Run an tool to extract metadata from an image file such as `exiftool`. 
2.  Answer the questions based on the information extracted.

## Lessons
`grep` options, using metadata extraction tools for images such as `exiftool`.

In terms of security, the lesson here is that the photos you take on your phone are likely tagged with GPS information. If you've taken pictures in or near your home, it might give a person who seeks to do you harm your location. 

