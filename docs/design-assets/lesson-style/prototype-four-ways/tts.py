import certifi; certifi.where=lambda: "/root/.ccr/ca-bundle.crt"
import asyncio,edge_tts,json
T="وَعِنْدَ التَّعَوُّذِ وَالْبَسْمَلَةِ أَرْبَعَةُ أَوْجُهٍ، كُلُّهَا صَحِيحَةٌ جَائِزَةٌ: قَطْعُ الْجَمِيعِ، ثُمَّ قَطْعُ التَّعَوُّذِ وَوَصْلُ الْبَسْمَلَةِ بِالتِّلَاوَةِ، ثُمَّ وَصْلُ التَّعَوُّذِ بِالْبَسْمَلَةِ وَقَطْعُهَا عَنِ التِّلَاوَةِ، ثُمَّ وَصْلُ الْجَمِيعِ."
async def main():
  c=edge_tts.Communicate(T,"ar-SA-HamedNeural",boundary="WordBoundary")
  words=[]
  with open("voice.mp3","wb") as f:
    async for ch in c.stream():
      if ch["type"]=="audio": f.write(ch["data"])
      elif ch["type"]=="WordBoundary": words.append((ch["offset"]/1e7,ch["duration"]/1e7,ch["text"]))
  json.dump(words,open("words.json","w"),ensure_ascii=False)
  for w in words: print(round(w[0],2),w[2])
asyncio.run(main())
