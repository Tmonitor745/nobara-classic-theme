# Nobara Classic Theme

Unofficial continuation of the retired `kde-nobara` theme.
Not affiliated with or supported by the Nobara Project.

Requires Nobara Linux. Tested on Nobara 44.

## Install

    sudo dnf copr enable tmonitor745/nobara-classic-theme fedora-44-x86_64
    sudo dnf install nobara-classic-theme

## Apply

    plasma-apply-lookandfeel --apply org.nobaraproject.desktop
    plasma-apply-colorscheme Nobara

For violet folders:

    sudo papirus-folders -C violet --theme Papirus-Dark

## Removal

Switch your theme to a different global theme then run:

    sudo dnf remove nobara-classic-theme

## Credits

Original theme by GloriousEggroll and Nobara contibutors. Window decoration by
Vince Liuice.
