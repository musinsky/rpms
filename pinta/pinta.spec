# !!! This build requires network access !!!
# error NU1301: Unable to load the service index for source https://api.nuget.org/v3/index.json
# Copr: enable "Enable internet access during builds" in project settings (not recommended)

Name:      pinta
Version:   3.1.2
Release:   1%{?dist}
Summary:   Edit images and paint digitally

License:   MIT
URL:       https://www.pinta-project.com/
#          https://github.com/PintaProject/Pinta/releases/download/3.1.2/pinta-3.1.2.tar.gz # build1 (dotnet)
#          https://github.com/PintaProject/Pinta/archive/refs/tags/3.1.2.tar.gz             # build2 (autogen)
Source0:   https://github.com/PintaProject/Pinta/archive/refs/tags/%{version}.tar.gz

%global debug_package %{nil}

BuildRequires: dotnet-sdk-10.0
BuildRequires: autoconf autoconf-archive automake desktop-file-utils
BuildRequires: gettext intltool make
BuildRequires: gdk-pixbuf2
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)

Requires: hicolor-icon-theme
Requires: dotnet-runtime-10.0
Requires: libadwaita

%description
Pinta is a free, open-source program for drawing and image editing.
It is a GTK clone of Paint.Net 3.0.

%prep
%setup -qn Pinta-%{version}

%build
./autogen.sh
%configure --prefix=%{_prefix}
export SSL_CERT_FILE=/etc/pki/ca-trust/extracted/pem/tls-ca-bundle.pem
%make_build

%install
%make_install
%find_lang %{name}

%files -f %{name}.lang
%{_bindir}/%{name}
%{_libdir}/%{name}
%{_libdir}/pkgconfig/%{name}.pc
%{_datadir}/applications/*
%{_datadir}/icons/hicolor/*
%{_datadir}/man/man1/%{name}*
%{_metainfodir}/*

%changelog
* Tue Dec 15 2026 Jan Musinsky <musinsky@gmail.com> - 3.1.2-1
- Initial Pinta build
- Not for Copr (requires network access)
