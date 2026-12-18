#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""やさしい版テンプレから1テーマ試作ページを組み立てる（にんてい）"""
import io, os

SRC = "/home/iijima/admin-research/bunkyo/文京区高齢者福祉ガイド_やさしい日本語版.html"
OUT = "/home/iijima/admin-research/bunkyo/文京区_やさしい_試作_にんてい_v1.html"

lines = io.open(SRC, encoding="utf-8").read().split("\n")
head = "\n".join(lines[:118])          # 1..118 (<style>..</head>)
tail = "\n".join(lines[431:])          # <footer ...>〜末尾

head = head.replace(
    "<title>やさしい日本語版｜文京区高齢者福祉ガイド</title>",
    "<title>やさしい日本語版｜介護の認定（要介護認定）</title>")
head = head.replace(
    '<meta name="description" content="文京区の介護保険と、高齢者が使えるサービスを、やさしい日本語で案内します。相談先の電話番号と、文京区だけのサービス17件を載せています。">',
    '<meta name="description" content="介護の認定（要介護認定）の手順を、やさしい日本語で説明します。お金と期間、持っていくもの、相談先の電話番号。">')

main = """
<body>
<a class="skip" href="#main">本文へスキップ</a>

<header class="site">
  <div class="hrow">
    <p class="htitle"><a href="#top">やさしい日本語版 文京区高齢者福祉ガイド</a></p>
    <nav class="hnav" aria-label="ページ内メニュー">
      <a href="#tel">電話</a>
      <a href="#nintei">にんてい</a>
      <a href="#mochimono">持ちもの</a>
    </nav>
    <div class="fs" role="group" aria-label="文字の大きさ">
      <span>文字</span>
      <button type="button" data-size="18" aria-pressed="false">小</button>
      <button type="button" data-size="21" aria-pressed="true">標準</button>
      <button type="button" data-size="24" aria-pressed="false">大</button>
    </div>
  </div>
</header>

<main id="main" class="wrap">
<a id="top"></a>

<div class="intro">
  <h2>このページの説明</h2>
  <p><strong>介護保険</strong>を使うには、まず<strong>介護の認定（要介護認定）</strong>という手続きが要ります。</p>
  <p>このページは、その手続きだけを説明します。読むのに5分かかります。</p>
  <p>むずかしい言葉は、かんたんな言葉に言い換えました。かっこの中が、正式な名前です。</p>
</div>

<section id="tel" aria-labelledby="h-tel">
  <h2 class="sec" id="h-tel">まず、迷ったら電話</h2>
  <div class="telbox">
    <p><strong>どこに聞くか分からないとき</strong>は、ここに電話してください。</p>
    <div class="telrow"><a class="telbtn" href="tel:0358031213">03-5803-1213 高齢福祉課</a></div>
    <div class="telrow"><a class="telbtn" href="tel:0338127111">03-3812-7111 文京区役所</a></div>
    <p class="lead">相談は無料です。家族が電話してもいいです。</p>
  </div>
</section>

<section id="nintei" aria-labelledby="h-nintei">
  <h2 class="sec" id="h-nintei">認定の手順は4つ</h2>

  <p class="lead"><strong>お金と期間</strong>を先にいうと、こうです。</p>
  <ul class="pricelist">
    <li>申請の費用：<strong>0円</strong></li>
    <li>ケアマネジャーに頼む費用：<strong>0円</strong></li>
    <li>サービスを使う費用：<strong>多くの人は1割</strong>が自分の負担（収入によって2割・3割の人もいる）</li>
    <li>結果が出るまで：<strong>だいたい1か月</strong></li>
  </ul>

  <ol class="steps">
    <li>
      <span class="steptag">手順 1</span>
      <h3>区か相談所で「申請したい」と言う</h3>
      <p>高齢福祉課か、近くの<strong>高齢者あんしん相談センター</strong>に行きます。電話でも大丈夫です。</p>
      <p>本人が行けないときは、家族が申請することもできます。</p>
    </li>
    <li>
      <span class="steptag">手順 2</span>
      <h3>家に、調査に来ます</h3>
      <p>区の人が家に来て、体の具合や暮らしのことを聞きます。だいたい1時間です。</p>
      <p>普段どおりで大丈夫。できないことを、できないまま教えてください。</p>
    </li>
    <li>
      <span class="steptag">手順 3</span>
      <h3>結果の手紙が届きます</h3>
      <p>だいたい1か月で届きます。7つの段階に分かれます。</p>
      <p><strong>要支援1・2</strong> と <strong>要介護1〜5</strong> です。</p>
    </li>
    <li>
      <span class="steptag">手順 4</span>
      <h3>ケアマネジャーとサービスを決める</h3>
      <p><strong>ケアマネジャー（介護支援専門員）</strong>は、計画を一緒に作る人のことです。</p>
      <p>どこに頼むか決まって、サービスが始まります。</p>
    </li>
  </ol>

  <p class="src">出典: 文京区「わたしたちの介護保険」令和8年4月版（家族も申請できること・自己負担1〜3割の記載を含む）／<a href="https://www.city.bunkyo.lg.jp/b020/p000544.html" target="_blank" rel="noopener">文京区「申請からサービス利用までの流れ」</a>（本人又は代理人（家族・成年後見人等）が申請できる）。</p>
</section>

<section id="mochimono" aria-labelledby="h-mochimono">
  <h2 class="sec" id="h-mochimono">持っていくもの（3つ）</h2>
  <ul class="pricelist">
    <li>介護保険の保険証（介護保険被保険者証）</li>
    <li>医療保険が分かるもの</li>
    <li>マイナンバーが分かるカード</li>
  </ul>
  <p class="lead">分からないときは、何も持たずに電話で聞いてください。</p>
</section>

<section aria-labelledby="h-note">
  <h2 class="sec" id="h-note">だいじなこと</h2>
  <p class="notice">認定がなくても、相談はできます。<br>「まだ申請したくない」と思ったら、電話で話すだけでもいいです。</p>
</section>

</main>
"""

out = head + "\n" + main + "\n" + tail
io.open(OUT, "w", encoding="utf-8").write(out)
print("wrote", OUT, len(out))
