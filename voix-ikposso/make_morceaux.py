import json, ast
cells=[]
def md(t): cells.append({"cell_type":"markdown","metadata":{},"source":t})
def code(t): cells.append({"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":t})

md("""# 🎤 WABƲƐ — Dictée ikposso, version Colab « par morceaux »

Colab gratuit coupe au bout d'environ 1 heure. Ce carnet apprend donc **un morceau à la fois** (environ 35 minutes) et **enregistre tout dans Google Drive** (dossier `WABUE-dictee-ikposso`).
Quand Colab coupe, on relance plus tard : il **reprend là où il s'est arrêté**.

## Mode d'emploi (à chaque fois)
1. Menu **Exécution → Modifier le type d'exécution → GPU (T4)** → Enregistrer.
2. Menu **Exécution → Tout exécuter**.
3. Accepter l'accès à **Google Drive** quand il le demande.
4. À la fin, le carnet affiche « Morceau n° … terminé ». On recommence plus tard pour le morceau suivant.

Depuis le morceau 8, chaque morceau apprend sur de **nouvelles voix** (24 fichiers WAXAL au total, soit 12 morceaux pour en faire le tour).

Données : *WAXAL, Google Research (2025), CC-BY-4.0*, partie ikposso `kpo`. Modèle de départ : MMS de Meta (`facebook/mms-1b-all`). Orthographe : celle de WABƲƐ (ʋ, ɩ).
""")

code("""# 1. Installer les outils et brancher Google Drive
!pip install -q jiwer soundfile librosa gradio
import os, json, time
from google.colab import drive
drive.mount("/content/drive")
DRIVE = "/content/drive/MyDrive/WABUE-dictee-ikposso"
os.makedirs(DRIVE, exist_ok=True)
ETAT_F = f"{DRIVE}/etat.json"
etat = json.load(open(ETAT_F)) if os.path.exists(ETAT_F) else {"morceau": 0, "historique": []}
print("Morceaux déjà terminés :", etat["morceau"])
""")

code("""# 2. Vérifier qu'on a bien un GPU
import torch
assert torch.cuda.is_available(), "Pas de GPU : menu Exécution > Modifier le type d'exécution > GPU (T4)"
print("GPU :", torch.cuda.get_device_name(0))
""")

code("""# 3. Réglages
FICHIERS_PAR_MORCEAU = 2    # 2 fichiers WAXAL (environ 1 200 phrases) par morceau
N_TRAIN_TOTAL        = 24   # on utilise maintenant les 24 fichiers WAXAL (de nouvelles voix à chaque morceau)
N_TEST_MAX           = 150
MAX_SECONDES         = 30
MINUTES_MAX          = 35   # arrêt propre avant que Colab coupe
SAUVE_TOUS_LES       = 20   # sauvegarde dans Drive tous les 20 pas
m = etat["morceau"]
premiers = [(m * FICHIERS_PAR_MORCEAU + k) % N_TRAIN_TOTAL for k in range(FICHIERS_PAR_MORCEAU)]
print(f"Morceau n° {m + 1} : fichiers d'entraînement {premiers}")
""")

code("""# 4. Télécharger seulement les fichiers de ce morceau
from huggingface_hub import hf_hub_download
from datasets import load_dataset
f = lambda partie, i, total: hf_hub_download("google/WaxalNLP", f"data/ASR/kpo/{partie}-{i:05d}-of-{total:05d}.parquet", repo_type="dataset")
ds = load_dataset("parquet", data_files={"train": [f("train", i, 24) for i in premiers], "test": [f("test", 0, 4)]})
print(ds)
""")

code("""# 5. Son à 16 kHz
from datasets import Audio
audio_col = next((c for c, ft in ds["train"].features.items() if isinstance(ft, Audio)), None) or next(c for c in ds["train"].column_names if "audio" in c.lower())
ds = ds.cast_column(audio_col, Audio(sampling_rate=16000))
if audio_col != "audio":
    ds = ds.rename_column(audio_col, "audio")
ds["test"] = ds["test"].select(range(min(N_TEST_MAX, len(ds["test"]))))
""")

code("""# 6. Orthographe WABƲƐ : tous les u deviennent ʋ, tous les i deviennent ɩ (décision d'Alexi), et ponctuation
import re, unicodedata
REMPLACE = {"ʊ": "ʋ", "Ʊ": "Ʋ", "ɪ": "ɩ", "ι": "ɩ", "Ɪ": "Ɩ",  # ı (sans point) et İ ajoutés
            "u": "ʋ", "U": "Ʋ", "i": "ɩ", "I": "Ɩ", "ı": "ɩ", "İ": "Ɩ"}   # règle WABƲƐ : tous les u -> ʋ, tous les i -> ɩ
PONCT = re.compile(r"[\\.,;:!\\?\\\"“”«»\\(\\)\\[\\]…–—\\-_/']")
def normalise(t):
    t = unicodedata.normalize("NFD", t or "")
    for a, b in REMPLACE.items():
        t = t.replace(a, b)
    t = unicodedata.normalize("NFC", t).lower()
    return re.sub(r"\\s+", " ", PONCT.sub(" ", t)).strip()
ds = ds.map(lambda b: {"texte": normalise(b["transcription"])})
ds = ds.filter(lambda b: len(b["texte"]) > 0)
""")

code("""# 7. Alphabet : créé au 1er morceau, puis toujours le même (gardé dans Drive)
VOCAB_F = f"{DRIVE}/vocab.json"
if not os.path.exists(VOCAB_F):
    lettres = set()
    for t in list(ds["train"]["texte"]) + list(ds["test"]["texte"]):
        lettres.update(t)
    vocab = {c: i for i, c in enumerate(sorted(lettres))}
    vocab["|"] = vocab.pop(" ")
    vocab["[UNK]"] = len(vocab)
    vocab["[PAD]"] = len(vocab)
    json.dump({"kpo": vocab}, open(VOCAB_F, "w", encoding="utf-8"), ensure_ascii=False)
print("Alphabet :", " ".join(sorted(json.load(open(VOCAB_F, encoding="utf-8"))["kpo"])))
""")

code("""# 8. Processeur (texte + son)
import numpy as np
from transformers import Wav2Vec2CTCTokenizer, Wav2Vec2FeatureExtractor, Wav2Vec2Processor
tokenizer = Wav2Vec2CTCTokenizer(VOCAB_F, unk_token="[UNK]", pad_token="[PAD]", word_delimiter_token="|", target_lang="kpo")
feature_extractor = Wav2Vec2FeatureExtractor(feature_size=1, sampling_rate=16000, padding_value=0.0, do_normalize=True, return_attention_mask=True)
processor = Wav2Vec2Processor(feature_extractor=feature_extractor, tokenizer=tokenizer)
def prepare(b):
    a = b["audio"]
    b["input_values"] = processor(a["array"], sampling_rate=16000).input_values[0]
    b["duree"] = len(a["array"]) / 16000
    b["labels"] = processor(text=b["texte"]).input_ids
    return b
ds = ds.map(prepare, remove_columns=ds["train"].column_names)
ds = ds.filter(lambda x: x < MAX_SECONDES, input_columns=["duree"])
print(ds)
""")

code("""# 9. Lots et mesure de qualité
from dataclasses import dataclass
import jiwer
@dataclass
class Collator:
    processor: Wav2Vec2Processor
    def __call__(self, features):
        batch = self.processor.pad([{"input_values": f["input_values"]} for f in features], padding=True, return_tensors="pt")
        lab = self.processor.pad(labels=[{"input_ids": f["labels"]} for f in features], padding=True, return_tensors="pt")
        batch["labels"] = lab["input_ids"].masked_fill(lab.attention_mask.ne(1), -100)
        return batch
collator = Collator(processor=processor)
def metriques(pred):
    ids = np.argmax(pred.predictions, axis=-1)
    pred.label_ids[pred.label_ids == -100] = processor.tokenizer.pad_token_id
    p = processor.batch_decode(ids); r = processor.batch_decode(pred.label_ids, group_tokens=False)
    paires = [(a, b) for a, b in zip(r, p) if a.strip()]
    r2 = [a for a, _ in paires]; p2 = [b if b.strip() else "-" for _, b in paires]
    return {"wer": jiwer.wer(r2, p2), "cer": jiwer.cer(r2, p2)}
""")

code("""# 10. Charger MMS + l'adaptateur ikposso déjà appris (s'il existe dans Drive)
from transformers import Wav2Vec2ForCTC
from safetensors.torch import load_file, save_file
model = Wav2Vec2ForCTC.from_pretrained(
    "facebook/mms-1b-all", attention_dropout=0.0, hidden_dropout=0.0, feat_proj_dropout=0.0, layerdrop=0.0,
    ctc_loss_reduction="mean", pad_token_id=processor.tokenizer.pad_token_id,
    vocab_size=len(processor.tokenizer), ignore_mismatched_sizes=True)
model.init_adapter_layers()
model.freeze_base_model()
adapt = model._get_adapters()
for p in adapt.values():
    p.requires_grad = True
ADAPT_F = f"{DRIVE}/adapter.kpo.safetensors"
if os.path.exists(ADAPT_F):
    sauve = load_file(ADAPT_F)
    with torch.no_grad():
        for k, p in adapt.items():
            if k in sauve and sauve[k].shape == p.shape:
                p.copy_(sauve[k])
    print("✅ Adaptateur repris depuis Google Drive")
else:
    print("Premier morceau : on part de zéro")

def sauver_adaptateur():
    tmp = ADAPT_F + ".tmp"
    save_file({k: v.detach().cpu().contiguous() for k, v in model._get_adapters().items()}, tmp, metadata={"format": "pt"})
    os.replace(tmp, ADAPT_F)
""")

code("""# 11. Entraîner ce morceau (arrêt propre après MINUTES_MAX, sauvegarde régulière)
import inspect
from transformers import TrainingArguments, Trainer, TrainerCallback
class Garde(TrainerCallback):
    def on_train_begin(self, args, state, control, **kw):
        self.t0 = time.time()
    def on_step_end(self, args, state, control, **kw):
        if state.global_step % SAUVE_TOUS_LES == 0:
            sauver_adaptateur()
        if time.time() - self.t0 > MINUTES_MAX * 60:
            print("⏱️ Temps du morceau atteint : arrêt propre")
            control.should_training_stop = True
        return control
_ta = inspect.signature(TrainingArguments.__init__).parameters
reglages = dict(output_dir="/content/tmp-entrainement", group_by_length=True,
    per_device_train_batch_size=4, per_device_eval_batch_size=4, gradient_accumulation_steps=4,
    num_train_epochs=1, gradient_checkpointing=True, fp16=True, learning_rate=1e-3 if etat["morceau"] < 7 else 5e-4,
    warmup_steps=30 if etat["morceau"] == 0 else 0, lr_scheduler_type="constant_with_warmup",
    save_strategy="no", logging_steps=10, report_to="none")
reglages["eval_strategy" if "eval_strategy" in _ta else "evaluation_strategy"] = "no"
args = TrainingArguments(**{k: v for k, v in reglages.items() if k in _ta})
_tr = inspect.signature(Trainer.__init__).parameters
_proc = {"processing_class": processor.feature_extractor} if "processing_class" in _tr else {"tokenizer": processor.feature_extractor}
trainer = Trainer(model=model, data_collator=collator, args=args, compute_metrics=metriques,
                  train_dataset=ds["train"], eval_dataset=ds["test"], callbacks=[Garde()], **_proc)
trainer.train()
sauver_adaptateur()
""")

code("""# 12. Mesurer et noter le progrès dans Drive
res = trainer.evaluate()
etat["morceau"] += 1
etat["historique"].append({"morceau": etat["morceau"], "wer": round(res.get("eval_wer", -1), 3), "cer": round(res.get("eval_cer", -1), 3)})
json.dump(etat, open(ETAT_F, "w"), indent=1)
processor.save_pretrained(DRIVE)
for h in etat["historique"]:
    print(f"Morceau {h['morceau']} : erreurs mots {h['wer']*100:.0f} %, erreurs lettres {h['cer']*100:.0f} %")
print(f"✅ Morceau n° {etat['morceau']} terminé et enregistré dans Google Drive > WABUE-dictee-ikposso")
""")

code("""# 13. Exemples : ce que le modèle entend vs le texte réel
model.eval()
for i in range(5):
    ex = ds["test"][i]
    with torch.no_grad():
        logits = model(torch.tensor([ex["input_values"]]).to(model.device)).logits
    print("Réel  :", processor.decode(ex["labels"], group_tokens=False))
    print("Modèle:", processor.decode(torch.argmax(logits, dim=-1)[0])); print("---")
""")

code("""# 14. Démo micro (facultatif) : parlez ikposso, le modèle écrit
import gradio as gr, librosa, unicodedata
# Lettres qui se ressemblent : on affiche toujours les vraies lettres ikposso (ι, ı, ɪ, i -> ɩ ; ʊ, u -> ʋ)
SOSIES = {"ι": "ɩ", "ı": "ɩ", "ɪ": "ɩ", "i": "ɩ", "ʊ": "ʋ", "u": "ʋ"}
def propre(t):
    t = unicodedata.normalize("NFD", t or "")
    for a, b in SOSIES.items():
        t = t.replace(a, b)
    return unicodedata.normalize("NFC", t)
# Correcteur WABƲƐ : remplace les mots mal écrits par les mots ikposso validés du site (w/v, y/ɣ, mots collés/coupés)
import urllib.request, importlib, sys
BASE = "https://raw.githubusercontent.com/adomhub/WABOU-WAB-/main/voix-ikposso/"
for f in ["correcteur_dictee.py", "mots-wabue.txt", "phrases-wabue.txt"]:
    urllib.request.urlretrieve(BASE + f, "/content/" + f)
sys.path.insert(0, "/content"); import correcteur_dictee; importlib.reload(correcteur_dictee)
CORRECTEUR = correcteur_dictee.Correcteur.depuis_fichier("/content/mots-wabue.txt")
def dicter(chemin):
    if chemin is None:
        return ""
    son, _ = librosa.load(chemin, sr=16000)
    entree = processor(son, sampling_rate=16000, return_tensors="pt").input_values.to(model.device)
    with torch.no_grad():
        logits = model(entree).logits
    brut = propre(processor.decode(torch.argmax(logits, dim=-1)[0]))
    return brut, CORRECTEUR.corriger(brut)
gr.Interface(fn=dicter, inputs=gr.Audio(sources=["microphone", "upload"], type="filepath"),
             outputs=[gr.Textbox(label="Ce que le modèle entend"), gr.Textbox(label="Corrigé avec les mots de WABƲƐ")], title="WABƲƐ — Dictée ikposso (essai)").launch(share=True)
""")

code("""# 15. Modèle de langue ikposso : la dictée apprend quelles suites de mots existent (environ 10 minutes)
!pip install -q --no-deps pyctcdecode pygtrie
import urllib.request, importlib, sys, os, json, numpy as np, torch, jiwer, time
BASE = "https://raw.githubusercontent.com/adomhub/WABOU-WAB-/main/voix-ikposso/"
for f in ["lm_wabue.py", "phrases-wabue.txt"]:
    urllib.request.urlretrieve(BASE + f, "/content/" + f)
sys.path.insert(0, "/content"); import lm_wabue; importlib.reload(lm_wabue)

# a) Textes ikposso : toutes les phrases WAXAL d'entraînement (24 fichiers, seulement le texte) + les expressions validées de WABƲƐ
os.makedirs(f"{DRIVE}/lm", exist_ok=True)
CORPUS_F = f"{DRIVE}/lm/corpus.txt"
if not os.path.exists(CORPUS_F):
    import pyarrow.parquet as pq
    from huggingface_hub import HfFileSystem
    fs = HfFileSystem(); textes = []
    for i in range(24):
        with fs.open(f"datasets/google/WaxalNLP/data/ASR/kpo/train-{i:05d}-of-00024.parquet") as fh:
            textes += pq.read_table(fh, columns=["transcription"]).column(0).to_pylist()
        print(f"Fichier {i + 1}/24 lu", end="\\r")
    open(CORPUS_F, "w", encoding="utf-8").write("\\n".join(normalise(t) for t in textes))
phrases = [l for l in open(CORPUS_F, encoding="utf-8").read().split("\\n") if l.strip()]
phrases += [normalise(l) for l in open("/content/phrases-wabue.txt", encoding="utf-8") if l.strip() and not l.startswith("#")]
print(f"\\n{len(phrases)} phrases ikposso pour le modèle de langue")

# b) Ce que le modèle entend sur les phrases de test (calculé une seule fois)
vocab = processor.tokenizer.get_vocab()  # vocabulaire complet (avec <s> et </s>)
model.eval(); sorties, refs = [], []
for ex in ds["test"]:
    with torch.no_grad():
        lg = model(torch.tensor([ex["input_values"]]).to(model.device)).logits[0]
    sorties.append(torch.log_softmax(lg, -1).cpu().numpy())
    refs.append(processor.decode(ex["labels"], group_tokens=False))
gloutons = [processor.decode(np.argmax(o, -1)) for o in sorties]

# c) Réglage sur la 1re moitié des phrases de test, mesure honnête sur la 2e moitié
moitie = len(sorties) // 2
DEC = lm_wabue.faire_decodeur(vocab, phrases)
def wer_lm(alpha, beta, idx, unk=-4.0):
    DEC.reset_params(alpha=alpha, beta=beta, unk_score_offset=unk)
    hyp = [lm_wabue.nettoyer(DEC.decode(sorties[i], beam_width=30)) for i in idx]
    return jiwer.wer([refs[i] for i in idx], hyp)
meilleur = (None, 9e9); t0 = time.time()
for u in [-10.0, -4.0]:
    for a in [0.2, 0.5, 0.8]:
        for b in [0.5, 1.5]:
            w = wer_lm(a, b, range(moitie), u); print(f"  {w*100:.0f} %  (a={a} b={b} u={u})")
            if w < meilleur[1]: meilleur = ((a, b, u), w)
(ALPHA, BETA, UNK), _ = meilleur
idx2 = range(moitie, len(sorties))
avant = jiwer.wer([refs[i] for i in idx2], [gloutons[i] for i in idx2])
apres = wer_lm(ALPHA, BETA, idx2, UNK)
json.dump({"alpha": ALPHA, "beta": BETA, "unk": UNK, "wer_sans": avant, "wer_avec": apres}, open(f"{DRIVE}/lm/reglage.json", "w"))
print(f"\\n📊 SANS {avant*100:.0f} % → AVEC {apres*100:.0f} %")
print("(erreurs sur les mots, phrases jamais vues)")
print(f"réglage : a={ALPHA} b={BETA} u={UNK}, {time.time()-t0:.0f} s")
for i in list(idx2)[:3]:
    print("Réel  :", refs[i]); print("Sans  :", gloutons[i]); print("Avec  :", lm_wabue.nettoyer(DEC.decode(sorties[i], beam_width=30))); print("---")

# d) La démo micro utilise maintenant le modèle de langue (puis le correcteur WABƲƐ)
def dicter(chemin):
    if chemin is None:
        return "", "", ""
    son, _ = librosa.load(chemin, sr=16000)
    entree = processor(son, sampling_rate=16000, return_tensors="pt").input_values.to(model.device)
    with torch.no_grad():
        lp = torch.log_softmax(model(entree).logits[0], -1).cpu().numpy()
    brut = propre(processor.decode(np.argmax(lp, -1)))
    avec = propre(lm_wabue.nettoyer(DEC.decode(lp, beam_width=30)))
    return brut, avec, lm_wabue.choisir(CORRECTEUR, brut, avec)
gr.Interface(fn=dicter, inputs=gr.Audio(sources=["microphone", "upload"], type="filepath"),
             outputs=[gr.Textbox(label="Ce que le modèle entend"), gr.Textbox(label="Avec le modèle de langue"),
                      gr.Textbox(label="Corrigé avec les mots de WABƲƐ")], title="WABƲƐ — Dictée ikposso + modèle de langue").launch(share=True)
""")

code("""# 16. Test sur les voix de WABƲƐ (Togo) : prononciations et banque de voix validées par Alexi (lancer après la case 15)
urllib.request.urlretrieve(BASE + "test_voix_wabue.py", "/content/test_voix_wabue.py")
import test_voix_wabue; importlib.reload(test_voix_wabue)
DEC.reset_params(alpha=ALPHA, beta=BETA, unk_score_offset=UNK)
test_voix_wabue.tester(model, processor, DEC, CORRECTEUR, normalise, propre, lm_wabue.choisir)
""")

nb={"cells":cells,"metadata":{"accelerator":"GPU","colab":{"provenance":[],"gpuType":"T4"},"kernelspec":{"display_name":"Python 3","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":0}
json.dump(nb,open("voix-ikposso/dictee_ikposso_morceaux.ipynb","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for c in cells:
    if c["cell_type"]=="code":
        ast.parse("\n".join(l for l in c["source"].split("\n") if not l.strip().startswith("!")))
print("ok", len(cells))
