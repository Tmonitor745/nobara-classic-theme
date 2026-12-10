Name:           nobara-classic-theme
Version:        6.8.5
Release:        1%{?dist}
Summary:        Unofficial continuation of the kde-nobara theme since GE discontinued it
License:        GPL-2.0-only AND GPL-2.0-or-later AND GPL-3.0-only AND LGPL-2.0-or-later AND CC-BY-SA-4.0
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

Requires:       kde-filesystem
Requires:       papirus-icon-theme
Requires:       papirus-icon-theme-dark
Requires:       nobara-community-wallpapers
Recommends:     papirus-folders
Conflicts:      kde-nobara

%description
Continuation of the kde-nobara theme since GE discontinued it

%prep
%autosetup

%build

%install
mkdir -p %{buildroot}%{_datadir}/%{name}
cp -a usr/share/. %{buildroot}%{_datadir}/
cp -a extras/system-defaults/xdg %{buildroot}%{_datadir}/%{name}/

%files
%license LICENSE
%{_datadir}/%{name}/
%{_datadir}/aurorae/themes/Nobara/
%{_datadir}/color-schemes/Nobara.colors
%{_datadir}/icons/hicolor/scalable/actions/nobara-*.svg
%{_datadir}/icons/hicolor/scalable/places/nobara-*.svg
%{_datadir}/konsole/Nobara.*
%{_datadir}/plasma/desktoptheme/Nobara/
%{_datadir}/plasma/layout-templates/org.kde.plasma.desktop.nobaraPanel/
%{_datadir}/plasma/look-and-feel/org.nobaraproject.desktop/
%{_datadir}/plasma/plasmoids/org.kde.plasma.nobara.showdesktop/
%{_datadir}/plasmalogin/wallpapers/nobara/
%{_datadir}/sddm/themes/nobara/
%{_datadir}/themes/Nobara/

%changelog
* Thu Dec 10 2026 Tmonitor745 <tmonitor745@proton.me> - 6.8.5-1
- Plasma style now follows the active color scheme

* Tue Dec 08 2026 Tmonitor745 <tmonitor745@proton.me> - 6.8.4-1
- Community fork of kde-nobara 6.8.3-2
