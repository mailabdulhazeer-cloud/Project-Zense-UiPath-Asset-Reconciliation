# Workflows

`Main.xaml` stays at the repository root: it is the entry point
declared in `project.json`, and its default input paths
(`data/sample/...`) resolve relative to the project folder.

Future sub-workflows invoked from `Main.xaml` belong in this
folder. Do not move `Main.xaml` here without updating
`project.json` (`main` and `entryPoints[].filePath`) and
re-testing relative path resolution in UiPath Studio.
