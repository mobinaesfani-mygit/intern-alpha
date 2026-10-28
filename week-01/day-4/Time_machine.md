## TASK 01.4.B  Time Machine


>Step 1: Create story.txt

I created a file named "story.txt" in "week-01/day-4/" and wrote one line in it.

Hi my name is mobina.

Then I committed the file:

git add week-01/day-4/story.txt
git commit -m "docs(week01): add day4"

>Step 2: Add More Lines

I added one new line to the story and committed it.

I am a computer  student.

git add week-01/day-4/story.txt
git commit -m "docs(week-01/day-4):add line 2 in story.txt"

I repeated this process and made at least five commits.

>Step 3: Try git diff and git restore

I added a new line to the story but did not commit it.

The robot found a beautiful garden.

I used "git diff" to see the changes:

git diff

Then I used "git restore" to remove the new line:

git restore week-01/day-4/story.txt

I checked the file again with "git diff".

>Step 4: Check the Commit History

I used this command to see the commits:

git log --oneline 

Then I copied the hash of the second commit and used:

git show d892d88

This command showed the changes in that commit.


>Step 5: What I Learned

- "git log --oneline" shows the commit history.
- "git diff" shows changes that are not staged.
- "git restore" removes unstaged changes from a file.
- "git show" shows information about a commit.
- "git diff --staged" shows changes that are staged.
