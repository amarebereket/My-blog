# Run this after adding, renaming or removing a post-*.html file.
import glob, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob("post-*.html"))
open("posts.json", "w", encoding="utf-8").write(json.dumps(files, indent=1))
open("posts.js", "w", encoding="utf-8").write("window.POSTS=" + json.dumps(files) + ";")
print(len(files), "posts listed")
