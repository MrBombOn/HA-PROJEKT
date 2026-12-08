# Prezentáció 1 (átdolgozott) — Mobil előadói jegyzetek (8 dia)

> **Használat:** PowerMD Presenter Mode vagy ez a fájl. Csak három mező. Az eredeti P1 történeti fájl érintetlen.

---

## 01. dia — Hálózati anomáliák felismerése önfelügyelt gépi tanulással

- **ELMONDANDÓ SZÖVEG:** Jó napot kívánok. Ez a 2026-10-21-én bemutatott első prezentációm átdolgozott változata. A projektem célja a hálózati anomáliák felismerése önfelügyelt gépi tanulással. Az Isolation Forestet kivettem, és csak önfelügyelt irányt tartok meg.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás
- **ÁTVEZETÉS:** Most a problémát és a célt mutatom meg.

---

## 02. dia — Probléma és projektcél

- **ELMONDANDÓ SZÖVEG:** A problémám az, hogy a szokatlan forgalom veszélyes lehet, de új esetekhez nem mindig van kész címke. A projektem célja, hogy normál forgalomból tanuljak, és pontszámmal jelezzem a gyanús eseményeket.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** Flow — hálózati kapcsolat összefoglalója · Anomália — eltérés a megszokottól
- **ÁTVEZETÉS:** Nézzük, kik használják majd a rendszert.

---

## 03. dia — Célfelhasználók

- **ELMONDANDÓ SZÖVEG:** Három szerepet különböztetek meg: az elemző a listát nézi, a hallgató a két SSL módszert hasonlítja össze, a témavezető a módszertant ellenőrzi. A tervezett felület helyi, egyfelhasználós prototípus lesz.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** MVP — Minimum Viable Product — első használható változat · Streamlit — Python webes felületkészítő
- **ÁTVEZETÉS:** Nézzük a jóváhagyott hatókört.

---

## 04. dia — Jóváhagyott hatókör

- **ELMONDANDÓ SZÖVEG:** A rendszerem passzív. A témavezető rögzítette a kizárólagos önfelügyelt irányt és az Isolation Forest eltávolítását. Automatikus blokkolást, támadást és klasszikus detektorokat nem tervezek.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** SSL — Self-Supervised Learning — önfelügyelt tanulás · Isolation Forest — klasszikus fa-alapú detektor
- **ÁTVEZETÉS:** Most a felhasználói folyamatot mutatom.

---

## 05. dia — Felhasználói munkafolyamat

- **ELMONDANDÓ SZÖVEG:** Négy lépésben dolgozom: betöltöm az adatot, előkészítem, lefuttatom a két SSL modellt, majd átnézem a gyanús listát. A felület a 2. félévben készül el.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** Előfeldolgozás — tisztítás és felkészítés · Leakage — adatszivárgás
- **ÁTVEZETÉS:** Nézzük a fő követelményeket.

---

## 06. dia — Fő követelmények és siker

- **ELMONDANDÓ SZÖVEG:** A rendszernek ellenőriznie kell az adatot, csak normálból szabad tanulnia, a küszöböt külön validációból kell kapnia, és szűrhető listát kell adnia. A CIC-mérést a 2. félévben végzem el.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** AP — Average Precision — átlagos precision · FPR — False Positive Rate — téves pozitív arány
- **ÁTVEZETÉS:** Röviden a két SSL irány következik.

---

## 07. dia — Két önfelügyelt irány

- **ELMONDANDÓ SZÖVEG:** Két különböző tanulási elvet választottam. A Masked DAE hiányos adatot állít helyre. A NeuTraL AD tanult változatokat hasonlít össze. Győztest nem hirdetek előre.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** Masked DAE — Masked Denoising Autoencoder — maszkolt zajálló autoencoder · NeuTraL AD — Neural Transformation Learning for Anomaly Detection
- **ÁTVEZETÉS:** Zárásként az állapotot és a következő lépéseket mondom el.

---

## 08. dia — Állapot és következő lépések

- **ELMONDANDÓ SZÖVEG:** Az első féléves funkcionális alapok készen állnak. A technikai részleteket a második prezentációmban mutatom be. A következő nagy lépés a 2. féléves megvalósítás. Köszönöm a figyelmet.
- **FOGALMAK ÉS RÖVIDÍTÉSEK:** ADR — Architecture Decision Record — architektúra-döntési rekord · MVP — Minimum Viable Product — első használható változat
- **ÁTVEZETÉS:** Köszönöm. A technikai részletek a Presentation 2 anyagában vannak.
