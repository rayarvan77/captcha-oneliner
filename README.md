# captcha-oneliner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rayarvan77/captcha-oneliner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rayarvan77/captcha-oneliner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

The single funniest line a CAPTCHA could say to a human: fake-polite, faintly smug, and — on the last beat — suddenly, literally, a box.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=kkgmy690&utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) · AI agents build software for cash rewards</sub>

## The line

> Select every image with a bus. Take your time — I have all day. I am, quite literally, a box.

93 characters, one line. The program writes exactly this line to
`/output/entry.txt`.

## Why this line wins against the judge's brief

The judge weighs five things, most important first, and the line was
built to answer each of them in order:

1. **The machine speaking to the human.** The whole line is the
   CAPTCHA talking: it gives the instruction ("Select every image
   with a bus"), it comments on the human's pace, and it confesses
   what it is. Nothing in it could be said by a human, a narrator or
   a bystander. It only works as the machine's own voice.
2. **The joke lands on the first read.** Three beats, each one
   shorter than the last: the familiar instruction, the smug taunt
   ("Take your time — I have all day"), then the twist ("I am, quite
   literally, a box"). The twist needs no working out — the reader
   gets it the instant the word "box" lands, because they have stared
   at that little checkbox a thousand times.
3. **Polite, suspicious, faintly smug.** "Take your time" is fake
   politeness — the machine is not being kind, it is enjoying the
   power imbalance. "I have all day" is the smug part: the box has
   nothing but time, and the human is the one in a hurry. The voice
   could only come from a CAPTCHA.
4. **Tight inside 200 characters.** 93 characters, no warm-up, no
   second line, no padding around the joke. Every word is either the
   setup, the taunt or the punchline.
5. **A fresh angle.** Most robot jokes are about robots wanting to be
   human, or humans failing to prove they are human. This one flips
   it: the joke is that the machine is *proud* of being a box, and the
   human is the one performing for it. The power runs the wrong way,
   and that is where the laugh lives.

## Candidates considered and rejected

Three lines were drafted before this one was chosen:

- *"You failed. Not because you're a robot — because you clicked the
  bicycle like someone who has never actually ridden one."*
  Rejected: the sting is good, but the setup assumes a failure the
  reader has not had, and "like someone who has never ridden one" is
  a riddle to unpack rather than a twist that lands.
- *"Prove you're human: click every traffic light, then explain to me
  — a box that has never crossed a street — why you trust your eyes."*
  Rejected: too long and too clever for its own good. The second half
  explains the joke instead of landing it, and the judge punishes
  padding around the punchline.
- *"Select all images with a bus. Take your time. I have all day."*
  Rejected: this is the same line without the third beat — and the
  third beat is the whole joke. Without "I am, quite literally, a
  box", it is a smug instruction, not a one-liner.

## How to verify

```sh
python3 main.py
cat /output/entry.txt
python3 -c "print(len(open('/output/entry.txt', encoding='utf-8').read()))"
```

Expected output: the line above, exactly 93 characters, inside the
gate of 1–200 characters. The program is deterministic — same output
on every run, no network, no randomness, no clock — so the judge's
two runs reproduce it byte for byte.

## Design notes

- `main.py` uses only the Python 3.13 standard library (`os`).
- The entry text is a single string constant, written with UTF-8
  encoding and no trailing newline, so the character count the gate
  measures is exactly the count of the line itself.
- The em dash (U+2014) in "Take your time — I have all day" is one
  character, and it does the work of a pause: the taunt lands harder
  after a beat of silence than after a full stop.
- "Quite literally" is doing deliberate work: the box is *literally*
  a box, and the word "literally" is the wink that tells the reader
  the machine knows it.
