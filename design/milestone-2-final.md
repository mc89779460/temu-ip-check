# **Milestone 2 Final: System Design**

**Name:** Zhiming Hu

## **Part 1: My outcome and standards**

**My system will produce:** For each TEMU reference photo a designer picks, a listing package: a print-ready image file, a product title, and a one-page IP check sheet that shows the new image next to the reference photo with any risks flagged.

**It's for:** The designer and their supervisor, who use the check sheet to approve or drop the image. Operations only gets packages marked approved, so they can post right away.

**It starts from these inputs:** The reference photo and its TEMU link, the redrawn image from the designer, our warehouse file spec (PNG, 300 DPI, sRGB, transparent, 28x28 cm), the text in the image typed in by the designer (image-text.md), and our trademark keyword list.

| \# | Quality standard | Covered by |
| :---- | :---- | :---- |
| 1 | Every final image meets the warehouse spec: PNG, transparent background, 300 DPI, sRGB, 28x28 cm | File Spec Checker |
| 2 | The title and any text in the image have zero matches with our trademark keyword list | Title Writer, then Keyword Checker |
| 3 | Every check sheet shows the reference photo and the new image side by side, with the designer's decision filled in | Sheet Builder, then the designer (a person fills in the decision) |
| 4 | Nothing reaches operations without an "approved" mark | Handoff Checker, then operations (a person) |

## **Part 2: Agent cards**

The "too close" call stays with the designer, and posting stays with operations. Those two aren't agents.

### **Agent 1: Title Writer**

| Does the job of | The designer, writing the product title for a new image |
| :---- | :---- |
| **Its one job** | Write one draft title for the redrawn image |
| **Inputs** | design.png, the redrawn image from the designer. reference-link.md, the TEMU link the designer pasted in. keyword-check.md from the Keyword Checker, only if a title got sent back. trademark-keywords.md, our keyword list |
| **Output** | title.md, for the Keyword Checker |
| **Allowed to** | Read the package folder and the keyword list. Write only title.md. No commands, no web |
| **Standards it helps meet** | 2 |
| **Skills it uses** | Title Rules |

### **Agent 2: Keyword Checker**

| Does the job of | The designer, running the trademark check on the title and the text in the image |
| :---- | :---- |
| **Its one job** | Compare the title and the image text to the trademark keyword list |
| **Inputs** | title.md from the Title Writer. image-text.md, the text in the image typed in by the designer. design.png from the designer. trademark-keywords.md, our keyword list |
| **Output** | keyword-check.md, with Pass or a list of matched words. A title match goes back to the Title Writer. Everything else goes to the Sheet Builder |
| **Allowed to** | Read the package folder and the keyword list. Write only keyword-check.md. It can't change the title or the image. No commands, no web |
| **Standards it helps meet** | 2 |
| **Skills it uses** | Keyword Check |

### **Agent 3: File Spec Checker**

| Does the job of | The designer, checking the file before it goes to the US warehouse |
| :---- | :---- |
| **Its one job** | Check the image file against the warehouse spec |
| **Inputs** | design.png from the designer. The warehouse spec, which is built into its skill |
| **Output** | spec-check.md, with pass or fail for each rule, for the Sheet Builder |
| **Allowed to** | Read design.png. Run one script that reads the format, size, DPI, and color profile. Write only spec-check.md. It can't edit or fix the image. No web |
| **Standards it helps meet** | 1 |
| **Skills it uses** | Warehouse File Spec |

### **Agent 4: Sheet Builder**

| Does the job of | The designer, pulling up the reference photo next to the new image before they decide |
| :---- | :---- |
| **Its one job** | Build the one-page IP check sheet |
| **Inputs** | reference.png, the reference photo from TEMU. design.png. title.md. keyword-check.md. spec-check.md |
| **Output** | check-sheet.md, for the designer, with the decision field left blank |
| **Allowed to** | Read the package folder. Write only check-sheet.md. It can't fill in approve or drop. No commands, no web |
| **Standards it helps meet** | 3 |
| **Skills it uses** | IP Check Sheet |

### **Agent 5: Handoff Checker**

| Does the job of | The designer, passing finished work to operations |
| :---- | :---- |
| **Its one job** | Copy approved packages into the to-operations folder |
| **Inputs** | check-sheet.md, after the designer fills in the decision |
| **Output** | The approved package in the to-operations folder, for operations. Also a count of how many it copied |
| **Allowed to** | Read the check sheets. Copy files into the to-operations folder. It can't change a decision, and it can't post anything. No web |
| **Standards it helps meet** | 4 |
| **Skills it uses** | Approved Only |

## **Part 3: Skills**

### **Skill 1: Title Rules**

| Used by | Title Writer |
| :---- | :---- |
| **What it's for** | Writing a draft title that won't fail the keyword check |
| **The steps or rules** | 1\. Write one title for the redrawn image. 2\. Don't use any word from the trademark keyword list. 3\. If the Keyword Checker sends a match back, rewrite it without that word. 4\. Label it Draft, the designer can change it |
| **Where the know-how came from** | Rule 1: Part 8 of my Milestone 1 Final, the one path. Rules 2 and 3: standard 2 and research log \#2, TEMU checks every listing against 9.5 million keywords. Rule 4: Part 7 of my Milestone 1 Final, the designer makes the final call |

### **Skill 2: Keyword Check**

| Used by | Keyword Checker |
| :---- | :---- |
| **What it's for** | Catching trademark words before TEMU does |
| **The steps or rules** | 1\. Read the title and image-text.md. If image-text.md is missing, mark the image text Missing. Don't call it a pass. 2\. Compare every word to trademark-keywords.md. 3\. Any match fails. List the word and where it was. 4\. Never say if an image is "too close." Only report matches |
| **Where the know-how came from** | Rules 1 to 3: standard 2 and research log \#2. Rule 4: research log \#5, the designer judges "too close" by eye and there's no written rule |

### **Skill 3: Warehouse File Spec**

| Used by | File Spec Checker |
| :---- | :---- |
| **What it's for** | Checking a file the same way every time before it goes to print |
| **The steps or rules** | 1\. The file is a PNG with a transparent background. 2\. It's 300 DPI. 3\. The color profile is sRGB. 4\. The size is 28x28 cm. 5\. Write pass or fail for each one. Never fix the file |
| **Where the know-how came from** | Rules 1 to 4: research log \#1, our warehouse spec, and \#4, AXO's print guide says the same. Rule 5: standard 1, the check is pass or fail |

### **Skill 4: IP Check Sheet**

| Used by | Sheet Builder |
| :---- | :---- |
| **What it's for** | Putting what the designer needs to see on one page |
| **The steps or rules** | 1\. Put the reference photo and the new image side by side at the top. 2\. Under them, show the title, the keyword check result, and the spec check result. 3\. Put any flagged risk in its own line so it's easy to see. 4\. Leave the approve or drop field blank. Never fill it in |
| **Where the know-how came from** | Rule 1: research log \#5 and standard 3, the designer decides by eye so they need both images together. Rules 2 and 3: Part 5 of my Milestone 1 Final, the sheet shows any risks flagged. Rule 4: research log \#3 and Part 7, one bad image can freeze the whole store so a person decides |

### **Skill 5: Approved Only**

| Used by | Handoff Checker |
| :---- | :---- |
| **What it's for** | Making sure operations only gets approved packages |
| **The steps or rules** | 1\. Read the decision field on each check sheet. 2\. Copy the package only if it says approved. 3\. Leave it where it is if the field is blank or says drop. 4\. Write down how many were approved and how many were copied. The two numbers have to match. 5\. Never post anything |
| **Where the know-how came from** | Rules 1 to 4: standard 4 and research log \#3, one bad link can freeze the whole store. Rule 5: Part 7 of my Milestone 1 Final, operations decides what gets posted |

## **Part 4: Sources**

| Source | What's in it | Read by | How it gets into my project folder | Do I have it? |
| :---- | :---- | :---- | :---- | :---- |
| reference.png | The reference photo from TEMU | Sheet Builder | The designer downloads it from the TEMU listing they picked | Not yet. I'm asking our Dallas designers for about 10 past ones |
| reference-link.md | The TEMU link for that photo | Title Writer | Copied and pasted from the browser | Not yet, it comes with the photos |
| design.png | The redrawn image the designer already made | Title Writer, Keyword Checker, File Spec Checker, Sheet Builder | Exported from Lingtu or our in-house app | Not yet, same 10 past images |
| Warehouse file spec | PNG, transparent, 300 DPI, sRGB, 28x28 cm | Built into the Warehouse File Spec skill | I typed the rules into the skill | Yes |
| trademark-keywords.md | Our trademark keyword list | Keyword Checker | Exported from our trademark check app, if it can be exported | Not yet. Needs checking. I have to ask whoever runs the check app |
| past-images folder | About 10 past images, some posted and some dropped for IP reasons | Me, when I test | Copied from our Dallas designers | Not yet. I can ask for them now |
| What counts as "too close" | Nothing written. The designer judges by eye | Nobody. It stays with the designer | It doesn't go in the folder | Needs checking, same as on my board |

## **Part 5: My course board**

**Board link:** https\://www\.figma.com/board/9SOn3Cv5dBllGvLmrzfHr5

**My biggest open question:** Where does our trademark keyword list really live? If it's only inside the check app and I can't export it, I don't know what the Keyword Checker would read.

What I found when I built it: I ran the first path (Title Writer, Keyword Checker, Sheet Builder) on a made-up sample input. The model couldn’t read the text inside design.png, so the Keyword Checker marked the image text as Missing instead of checking it. Next I need the designer to type the image text in, or add a step that reads it.

## Part 6: My first path

The path: A reference photo and the designer’s redrawn image go in, and one IP check sheet comes out for the designer to approve or drop.  
Agents on this path: Title Writer, Keyword Checker, Sheet Builder  
Skills on this path: Title Rules, Keyword Check, IP Check Sheet  
Sources on this path: reference.png, reference-link.md, design.png, image-text.md, trademark-keywords.md  
Human decision on this path: The designer reads the check sheet and fills in approve or drop.  
Standards I’ll check it against: 2 and 3  
Done when: For one real past image, the system makes title.md, keyword-check.md, and check-sheet.md, and the check sheet shows both images side by side with the decision field blank.  
Leaving for later: The File Spec Checker and the Handoff Checker. They don’t change what the designer sees on the check sheet, so the main path works without them. I’ll add them after the first path works.

## Part 7: Feedback and what I changed

1\. Feedback (Brandon): The Title Writer’s card didn’t give it the keyword list its own skill needs.  
What I changed: I added trademark-keywords.md to its Inputs and its Allowed to line, so the card and the Title Rules skill match now.  
2\. Feedback (Brandon, and my own test): The model couldn’t read the text inside design.png.  
What I changed: The designer now types the image text into image-text.md, and the Keyword Checker reads that file. If the file is missing, it says Missing instead of passing.  
3\. Feedback (Brandon): The whole keyword check depends on a list I don’t have yet.  
What I changed: I asked \[WHO\] whether the list can be exported as a file. They said \[ANSWER\].