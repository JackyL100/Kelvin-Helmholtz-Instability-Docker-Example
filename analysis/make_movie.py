'''
Converts the dbl outputs of the PLUTO simulation into a mp4 video of the simulation over time
'''
import matplotlib.pyplot as plt
import pyPLUTO as pp
import os
import glob
import subprocess

dbl_path = 'output'

def make_movie(property):
    # get all dbl files of property
    files = sorted(glob.glob(f"{dbl_path}/{property}.*.dbl"))
    skipped = []
    os.makedirs("frames", exist_ok=True)
    print(len(files))
    for i, f in enumerate(files):
        try:
            D = pp.Load(path=dbl_path,nout=i)
            pp.Image().display(D.d_vars['rho'], x1=D.x1, x2=D.x2, cpos="right")
            # pp.show()
            plt.savefig(f"frames/frame_{i:04d}.png")
        except Exception as exc:
            skipped.append((f, type(exc).__name__))
            print(f"  frame {i:4d}/{len(files)-1}   SKIPPED ({type(exc).__name__})")
            continue

    out = f"movie_{property}.mp4"
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-framerate", "24",
             "-pattern_type", "glob", "-i", "frames/frame_*.png",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-vf",
             "pad=ceil(iw/2)*2:ceil(ih/2)*2", out],
            check=True, capture_output=True)
        print(f"\nwrote {out}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("\nffmpeg not available (or failed) -- frames/ still written.")
        print("You can animate them elsewhere, or view them in order.")

if __name__ == '__main__':
    make_movie("rho")