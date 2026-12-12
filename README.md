# Starfall

Catch the falling stars and dodge the rocks: a small arcade game that plays inside
[Silverdash360](https://github.com/Digiex/Silverdash360) on the Xbox 360, among the console's games.

It is a Silverdash360 plugin, and the test app of the
[Silverdash360 store](https://github.com/Digiex/Silverdash360-Store): each release carries the store's manifest,
`silverdash-app.json`, beside the package, so the store lists every new release by itself.

## Installing

From the store in Silverdash360, or by hand: unzip a release's `starfall-<version>.zip` into
`Plugins\starfall\` beside Silverdash360's `default.xex`, and start Silverdash360 again.

## Building

Starfall builds against Silverdash360's own build. Clone [Silverdash360](https://github.com/Digiex/Silverdash360)
beside this repository and build it first (its `AVALONIA.md` has what that needs):

```
dotnet build -c Release ..\Silverdash360\src\Silverdash360.Avalonia
dotnet build -c Release src
python tools/pack.py
```

`src\bin\Release\Plugins\starfall\` is then the plugin as Silverdash installs it, and `dist\` has a release's assets:
the package, the manifest and the icon. A release is those three files, uploaded with the version as its tag:

```
gh release create v1.0.0 dist/* --title "Starfall 1.0.0"
```

The game is the Xbox 360 Homebrew App Development Kit's StarfallApp sample, made a plugin. Its sounds are made in
code as it starts.

## License

PolyForm Noncommercial License 1.0.0, as Silverdash360, which this is built from ([LICENSE.md](LICENSE.md)).
