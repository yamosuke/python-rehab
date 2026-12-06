新しいvenv環境の作り方

1. プロジェクトのフォルダに移動する

cd C:\dev\新しいプロジェクト名

2. 仮想環境を作る

python -m venv .venv

「venvっていう機能を使って、.venv っていう名前のフォルダに仮想環境を作ってね」っていう意味。フォルダの中に .venv ができればOK。名前は何でもいいけど、.venv にしておくのが一般的で、VS Codeも自動で見つけてくれるよ。

3. 仮想環境を有効にする（アクティベート）

.venv\Scripts\Activate.ps1

プロンプトの先頭に (.venv) が付けば成功。これでこのターミナルの python や pip が、.venv のものになる。

もし「スクリプトの実行が無効になっています」みたいな赤いエラーが出たら、先にこれを実行してね。

Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

PowerShellが安全のためにスクリプトの実行を止めてるだけで、-Scope Process だと今開いてるターミナルの間だけ許可する設定だよ。月曜のスクショのターミナルにも、VS Codeが自動でこれを実行してた跡が残ってたね。

コマンドプロンプトを使ってるなら、代わりにこっち。

.venv\Scripts\activate.bat

4. ライブラリを入れる

pip install pandas numpy

5. 使い終わったら無効にする（任意）

deactivate

ターミナルを閉じれば自動で抜けるから、普段は気にしなくていいよ。

作ったあとにやっておくこと
.gitignore に .venv/ を書く：.venv の中身は大きいし、PCごとに作り直すものだから、GitHubには上げないのが普通。python-rehab の .gitignore にも、たぶんもう書いてあると思う
pip freeze > requirements.txt：さっき話した「必要なライブラリの一覧」。こっちはGitHubに上げる
VS Codeでカーネルを .venv に切り替える：今朝やったやつだね
一言でまとめると
python -m venv .venv # 作る
.venv\Scripts\Activate.ps1 # 有効にする
pip install ○○ # 入れる

この3行だけ覚えておけば大丈夫。
