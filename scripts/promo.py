"""在本機 build22 工作目錄合成。只使用工作區既有音軌、截圖與實機錄影。"""
from pathlib import Path
import os, subprocess, random, json, hashlib, re

v = os.environ["V"]
assert re.fullmatch(r"v\.\d+\.\d+\.\d+-\d{8}", v)
dest = Path(os.environ["D"])/"promo"
out = dest/f"MasterOfMagic-{v}.mp4"
assert not out.exists()
temp = Path("reel")
temp.mkdir(exist_ok=True)
src = Path("/repo/docs/img")
old = Path("/p/dist/video/momcht-promo.mp4")
choice = "../build21/film/choice.mkv"
units = "film/units.mkv"
fonts = "/w/m5/tools/usr/share/fonts/opentype/noto/"
serif = fonts+"NotoSerifCJK-Bold.ttc"
latin = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
sans = fonts+"NotoSansCJK-Regular.ttc"
gold = "f2ce85"
cream = "fff1d1"
gems = ["63ce93","7bbaff","fc7861","cd93f6","ffefd3"]
def label(s,y,size,c=cream,x="(w-text_w)/2",font=serif):
    return f"drawtext=fontfile={font}:text='{s}':fontsize={size}:fontcolor=0x{c}:x={x}:y={y}:shadowcolor=black@0.6:shadowx=1:shadowy=2"
def line(x,y,w,h,c):
    return f"drawbox=x={x}:y={y}:w={w}:h={h}:color=0x{c}:t=fill"
def frame(x,y,w,h):
    return f"drawbox=x={x}:y={y}:w={w}:h={h}:color=0xcca15e:t=2"
def gems_at(y,gap,size):
    return [label("◆",f"{y}+2*sin(2*t+{j})",size,c,f"{640+(j-2)*gap}-text_w/2",sans) for j,c in enumerate(gems)]
def run(*args):
    subprocess.run(["ffmpeg","-v","error","-nostdin","-y","-filter_complex_threads","2","-filter_threads","2",*map(str,args)],check=True)
# 一張固定底圖，避免每幀重算星空。
rng=random.Random(57)
stars=[line(rng.randrange(1280),rng.randrange(720),i%2+1,i%2+1,"d9bcff@0.32") for i in range(210)]
bg=temp/"sky.png"
run("-f","lavfi","-i","gradients=s=1280x720:c0=0x37204f:c1=0x090817:x0=640:y0=310:x1=1200:y1=720:type=radial:d=1","-vf",",".join(stars),"-frames:v","1","-threads","1",bg)
# 秒數、章名、字幕、素材。影像區間以原始錄影秒數指定。
shots=[
 (5,"","五色魔法，兩個世界，一座王座",None),
 (6,"I    /    ARCANUS   +   MYRROR","從一座城出發，踏上兩個位面的征途",("../build21/film/world.mkv",0,18)),
 (5,"II    /    THE WIZARD","選擇巫師，決定誰將與你並肩作戰",(choice,114,139)),
 (5,"III    /    THE CITY","城牆之內，先蓋市集，還是先建軍營？",src/"cityscreen-buildings-cht.png"),
 (5,"IV    /    THE FIVE REALMS","自然、秘術、混沌、死亡、生命",src/"final-magic-1.60.png"),
 (5,"V    /    THE GRIMOIRE","翻開法典，召喚你的第一支援軍",src/"castspell-chinese-1.60.png"),
 (6,"VI    /    THE HIGH ELVES","高等精靈的力量，來自城裡的每一位市民",(choice,138,165)),
 (6,"VII    /    THE SWORDSMEN","在部隊資料頁，隨時切換原圖與 HD",(units,6,27)),
 (6,"VIII    /    THE COMPANY","同一隊劍士，細看頭盔與盾牌",["film/original.png","film/enhanced.png","crop=168:146:144:92","520:452"]),
 (5,"IX    /    FIELD NOTES","停一下看護甲，按右鍵讀完整說明",(units,28,43)),
 (6,"X    /    FOUR LANGUAGES","繁體中文　·　简体中文　·　日本語　·　English",(choice,55,102)),
 (5,"XI    /    THE BATTLEFIELD","山林之間，兩軍交鋒",Path("combat/hd.png")),
 (5,"XII    /    THE FRONT LINE","戰場近景，隊形與旗色一目了然",["combat/original.png","combat/hd.png","crop=312:250:172:116","552:442"]),
 (5,"XIII    /    THE THRONE","兩個世界，最後會由誰掌握魔法？",src/"mastery-chinese-1.60.png"),
 (5,"","魔法大帝　 ·　四語版",None)]
total=sum(row[0] for row in shots)
assert total==80
files={old}
parts=[]
for i,(d,chapter,caption,source) in enumerate(shots):
    target=temp/f"scene-{i:02}.mp4"
    parts.append("file "+target.name)
    args=["-i",str(bg)]
    chain=["[0:v]loop=loop=-1:size=1:start=0,setpts=N/(24*TB),fps=24,format=yuv420p[sky]"]
    top="sky"
    deco=[]
    if source is None:
        deco=[frame(34,32,1212,656),frame(41,39,1198,642),*gems_at(150,57,25),
          label("Master of Magic",218,94,gold,font=latin),line(373,352,534,1,"a87b54"),
          label("魔 法 大 帝",385,62),label(caption,530,26,"efcc96",font=sans)]
        if i:deco.append(label(v,600,19,"c2acd8",font=latin))
    else:
        deco=[label(chapter,16,18,gold,font=latin),label(caption,646,30),*gems_at(694,21,10)]
        if isinstance(source,list):
            for j,path in enumerate(source[:2]):
                files.add(Path(path))
                args+=["-i",path]
                w,h=map(int,source[3].split(":"))
                x,y=320+j*640-w//2,315-h//2
                chain+=[f"[{j+1}:v]{source[2]},scale={w}:{h}:flags=neighbor,setsar=1[p{j}]",
                        f"[{top}][p{j}]overlay={x}:{y}[pair{j}]"]
                top=f"pair{j}"
                deco.extend([frame(x-2,y-2,w+4,h+4),label(["原圖","HD"][j],566,26,gold,f"{320+j*640}-text_w/2")])
        else:
            if isinstance(source,tuple):
                path,a,b=source
                files.add(Path(path))
                args+=["-threads","1","-ss",str(a),"-t",str(b-a),"-i",path]
                vf=f"setpts=(PTS-STARTPTS)*{d}/{b-a},fps=24,"
            else:
                files.add(source)
                args+=["-i",str(source)]
                vf=""
            chain+=[f"[1:v]{vf}scale=1050:572:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=lanczos,setsar=1,drawbox=x=0:y=0:w=iw:h=ih:c=0xdcb067:t=2[art]",
                    "[sky][art]overlay=(W-w)/2:48[scene]"]
            top="scene"
    deco.extend(["format=yuv420p",f"trim=end_frame={d*24}","fade=in:0:8",f"fade=out:{d*24-9}:9"])
    chain.append(f"[{top}]"+",".join(deco)+"[v]")
    print(i,chapter,flush=True)
    run(*args,"-filter_complex",";".join(chain),"-map","[v]","-an","-threads",2,"-c:v","libx264","-preset","veryfast","-crf",16,"-r",24,"-t",d,target)
(temp/"list.txt").write_text("\n".join(parts)+"\n")
run("-f","concat","-safe",0,"-i",temp/"list.txt","-i",old,"-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-af","atempo=0.8,apad,afade=out:st=78:d=2","-movflags","+faststart","-t",total,out)
manifest=dict(version=v,distribution="含玩家工作區遊戲素材，僅供本機觀看。",audio="舊片既有音軌調為八成速度，片尾淡出。",sources={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)})
(dest/"rights.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
