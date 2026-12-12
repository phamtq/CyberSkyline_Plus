# [Cyber Skyline Plus - Gymnasium] : Custom File Format

## Challenge
We need to analyze a custom log format that we use to monitor data transfers on a secure network. Unfortunately, the parser was not committed to our code repository, but we do have a copy of the file format spec. See if you can use it and help us answer questions about the log file. Provide all date/timestamps as UTC.

_Q1 - 10 points_
What is the hostname of the server?
	
_Q2 - 10 points_
What is the plaintext flag in the log file?
	
_Q3 - 10 points_
On what date was the file created (in UTC)?
	
_Q4 - 10 points_
How many entries are in the log file?
	
_Q5 - 10 points_
How many total transferred bytes were recorded in the log?
	
_Q6 - 10 points_
How many unique IP addresses (both senders and receivers) are recorded?
	
_Q7 - 10 points_
Which IP address sent the most amount of data?
	
_Q8 - 10 points_
How many total bytes were sent by the above IP address that sent the most amount of data?
	
_Q9 - 20 points_
What was the busiest day (day with the most bytes transferred)? (Answer format is yyyy-mm-dd)

[Download File](files/Custom.File.Format.sky)
[Download File Format Info](files/file.format.md)

## Status
**Pending...**

![Still working on this thing](images/pending.gif)

## Approach
We're given a log file and a description of it's format for this challenge. We can start out by seeing what's in the file like we have with other Log Analysis challenges.

```bash
$ cat file.format.md
... a bunch of unreadable information ...
```

Given that it's likely a binary file, let's see if the `file` command can determine if it's actually a custom file or one based off another.

```bash
$ file Custom.File.Format.sky 
Custom.File.Format.sky: data
```

So it looks like we're going to have to dig into the file format information in order to complete this challenge. 

**Q1** _What is the hostname of the server?_

According to the file format specification, `hostname` information is contained in the 5th set of bytes of the header which beings at `0` (offset `0`). Using a program like `xxd`, a creation and analysis program for hexadecimal dump, we can see what the values are for the `hostname` field.

```bash
$ xxd Custom.File.Format.sky
00000000: 9153 4b59 0d0a 1a0a 015a 9a2b d000 0000  .SKY.....Z.+....
00000010: 0e73 6b79 2d73 6572 7665 722d 3731 3100  .sky-server-711.
00000020: 0000 1455 3074 5a4c 5642 4255 6c4d 744e  ...U0tZLVBBUlMtN
00000030: 7a4d 794e 513d 3d00 0000 a232 c7cc b7e5  zMyNQ==....2....
00000040: d415 d45a 9a44 f500 0006 c3e0 3a07 88e5  ...Z.D......:...
00000050: d415 d45a 9a7a bb00 0007 87f7 cd50 17b8  ...Z.z.......P..
00000060: ee00 205a 9a92 0b00 001d 858f 6e23 f0af  .. Z........n#..
00000070: 8634 715a 9ab6 6b00 0001 f6f7 cd50 174d  .4qZ..k......P.M
00000080: ff25 3c5a 9acc 0800 0000 d0af 8634 714d  .%<Z.........4qM
00000090: ff25 3c5a 9ad5 7c00 0013 ef58 ab65 efb1  .%<Z..|....X.e..
...
```

The magic bytes, which are the first few bytes of a file that help the system determine what file type a file is, are the first 8 bytes of the file. 

As a review, each character of a hex digit is 4 bits (a nibble) because digits can be between `0` through `F` or 0 through 15 (for 16 total digits). So if we look at this chart we can see that you can represent any number from 0 to 15 with 4 bits:

_ _ _ _
8 4 2 1

For example, if a hex value was `f` then it would be 15 and 15 can be represented by 1111 by adding up the numbers under the lines that have a 1 above the line (8+4+2+1). 

Given that, if we look at the first 8 bytes (64 bits or 16 hex digits) for the magic bytes, we get `9153 4b59 0d0a 1a0a` which matches what the spec tells us.

The `Version` is a single byte (8 bits or 2 hex digits) so it's `01`. 

With the `Creation Timestamp` the spec says that it "is a 32-bit Unix Timestamp, or 4 bytes".  Therefore the next few bytes we get `5a 9a2b d0`. 

The `Hostname Length` field is next and tells us how long the `hostname` is. According to the file format spec, it's a single 	`int` value and that `int` values are 32 bits, 4 bytes, or 8 hex digits). That gives us `00 0000 0e` which translates to a size of 14. It's important to note that we're working with Big-Endian notation. That's why there's a lot of zeros before we get the `e`

The `Hostname` is the next 14 bytes because each ASCII character is 1 byte. So the hex values of `73 6b79 2d73 6572 7665 722d 3731 31` results in `sky-server-711` which is confirmed by the output of `xxd`. 

```bash
00000000: 9153 4b59 0d0a 1a0a 015a 9a2b d000 0000  .SKY.....Z.+....
00000010: 0e73 6b79 2d73 6572 7665 722d 3731 3100  .sky-server-711.
```

And when we pop `sky-server-711` in for the answer we see that's the correct answer.

**Q2** _What is the plaintext flag in the log file?_

The next field is `Flag Length` which is `00 0000 14` which translate to `20` in decimal. 

So we need the next 20 bytes for the value for the `Flag` field. That's going to be `55 3074 5a4c 5642 4255 6c4d 744e 7a4d 794e 513d 3d`. When we convert that to ASCII values we get `U0tZLVBBUlMtNzMyNQ==`. That looks like a base64 encoding which, when translated, becomes `SKY-PARS-7325` which matches what the format of the flag is. And indeed, putting that in for the answers tells us we're correct!

**Q3** _On what date was the file created (in UTC)?_

We figured out what the hex values of this field previously in Q1 which was `5a 9a2b d0`. Translating this into an integer gives us `1520053200`. Using a Epoch & Unix timestamp conversion tool we get the date of `03-03-2018` which is the answer to this question.

**Q4** _How many entries are in the log file?_

The next field after `Flag` is `Number of entries` which is an integer (4 bytes, 8 hex digits). This gives us this series of hex values `00 0000 a2`. Translating that into an integer gives us `162` entries which is the correct answer.

**Q5** _How many total transferred bytes were recorded in the log?_

The field `Bytes Transferred` is the very last field for the body so one way to approach this is to just count the number of bytes are used up by the other remaining fields (`Source IP`, `Destination IP`, etc...) and multiple it by the number of entries to get to the next `Bytes Transferred` field.

But given that the remaining questions ask for things that can be handled with tools like `grep`, `wc`, etc... to extract information we should write a program. Since Python allows us to quickly prototype a working program, we'll use that. 



## Summary
1. 

## Lessons
