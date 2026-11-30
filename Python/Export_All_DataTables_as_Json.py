import unreal

reg = unreal.AssetRegistryHelpers.get_asset_registry()

regfilter = unreal.ARFilter(
    package_paths=[unreal.Name("/Game")],
    class_paths=[unreal.TopLevelAssetPath("/Script/Engine", "DataTable")],
    recursive_paths=True
)

assets = reg.get_assets(regfilter)
for assetdata in assets:
    data_table = unreal.AssetRegistryHelpers.get_asset(assetdata)
    file_path = data_table.get_path_name()
    unreal.log(f"Exporting: {file_path}")

    # Write Json Output
    folder = "C:\\users\\Public"
    dt = unreal.EditorAssetLibrary.load_asset(data_table.get_full_name())
    dt.export_to_json_file(f"{folder}\\{file_path}.json")