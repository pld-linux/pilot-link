# TODO:
# - java/tcl bindings subpackages
#
# Conditional build:
%bcond_without	perl	# Perl bindings
%bcond_without	python	# Python bindings
%bcond_with	tcl	# Tcl/Tk bindings
%bcond_without	tests	# unit tests
#
Summary:	File transfer utilities between Linux and PalmPilots
Summary(es.UTF-8):	Bibliotecas estáticas necesarias para generar aplicaciones Pilot
Summary(pl.UTF-8):	Narzędzia do przesyłania plików między Linuksem a PalmPilotami
Summary(pt_BR.UTF-8):	Utilitários de transferência de dados entre Unix e o Pilot
Summary(ru.UTF-8):	Утилита пересылки файлов между Linux и PalmPilot
Summary(uk.UTF-8):	Утиліта пересилки файлів між Linux та PalmPilot
Name:		pilot-link
Version:	0.15.0
Release:	2
License:	GPL v2+
Group:		Applications/Communications
Source0:	https://github.com/desrod/pilot-link/releases/download/v%{version}/%{name}-%{version}.tar.xz
# Source0-md5:	22bab5d4366f97d0e9ed47cf30f8ef34
Patch0:		%{name}-man.patch
Patch1:		%{name}-python-version.patch
Patch2:		%{name}-iconv-check.patch
URL:		https://github.com/desrod/pilot-link
BuildRequires:	autoconf >= 2.53
BuildRequires:	automake
BuildRequires:	bison
BuildRequires:	bluez-libs-devel
BuildRequires:	iconv
BuildRequires:	libpng-devel
BuildRequires:	libstdc++-devel
BuildRequires:	libtool
BuildRequires:	libusb-compat-devel
BuildRequires:	perl-ExtUtils-MakeMaker
BuildRequires:	perl-base >= 1:5.6
%{?with_perl:BuildRequires:	perl-devel >= 1:5.6}
BuildRequires:	pkgconfig
BuildRequires:	popt-devel
%if %{with python}
BuildRequires:	python3-devel
BuildRequires:	python3-setuptools
%endif
BuildRequires:	readline-devel >= 5.0
BuildRequires:	rpmbuild(macros) >= 1.745
%if %{with tcl}
BuildRequires:	tcl-devel >= 8.3.2
BuildRequires:	tk-devel >= 8.3.2
%endif
Requires:	%{name}-libs = %{version}-%{release}
Requires:	perl-PDA-Pilot = %{version}-%{release}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_ulibdir	%{_prefix}/lib

%description
This suite of tools allows you to upload and download programs and
data files between a Linux/UNIX machine and the PalmPilot. It has a
few extra utils that will allow for things like syncing the
PalmPilot's calendar app with Ical. Note that you might still need to
consult the sources for pilot-link if you would like the Python, Tcl,
or Perl bindings.

Now also with support for USB PalmOS devices (Sony CLIE, Palm m5xx,
Handspring Visor).

%description -l es.UTF-8
Bibliotecas estáticas necesarias para generar aplicaciones Pilot.

%description -l pl.UTF-8
Ten zestaw narzędzi pozwala na przesyłanie programów i plików z danymi
pomiędzy maszyną linuksową/uniksową a PalmPilotem. Ma kilka
dodatkowych narzędzi pozwalających na synchronizację kalendarza
PalmPilota z programem Ical. Aby używać interfejsu do Pythona, Tcl lub
Perla, może zaistnieć potrzeba zajrzenia do źródeł pilot-linka.

Obecna wersja działa również z urządzeniami z PalmOS wyposażonymi w
port USB (Sony CLIE, Palm m5xx, Handspring Visor).

%description -l pt_BR.UTF-8
Este conjunto de ferramentas permite transferir programas e dados
entre máquinas *nix e o Palm Pilot. Alguns utilitários extras permitem
coisas como sincronizar dados entre o calendário do Pilot e o Ical.

%description -l uk.UTF-8
Цей набір інструментів дозволяє вам переносити програми та файли даних
між системами Linux та PalmPilot. Він має також кілька додаткових
утиліт, які забезпечують такі речі як синхронизація календаря
PalmPilot та Ical.

%description -l ru.UTF-8
Этот набор инструментов позволяет вам переносить программы и файлы
данных между системами Linux и PalmPilot. Он имеет также несколько
дополнительных утилит, обеспечивающих такие вещи как синхронизация
календаря PalmPilot и Ical.

%package libs
Summary:	Pilot link shared libraries
Summary(pl.UTF-8):	Biblioteki współdzielone pilot-link
Group:		Libraries
Conflicts:	pilot-link < 0.12.5-11

%description libs
Pilot link shared libraries.

%description libs -l pl.UTF-8
Biblioteki współdzielone pilot-link.

%package devel
Summary:	Pilot development header files
Summary(es.UTF-8):	Archivos de inclusión para el desarrollo de programas
Summary(pl.UTF-8):	Pliki nagłówkowe do biblioteki pilot-link
Summary(pt_BR.UTF-8):	Arquivos de inclusão para o desenvolvimento de programas
Summary(ru.UTF-8):	Файлы для разработки программ взаимодействия с PalmPilot
Summary(uk.UTF-8):	Файли для розробки програм взаємодії з PalmPilot
Group:		Development/Libraries
Requires:	%{name}-libs = %{version}-%{release}

%description devel
This package contains the development headers that are used to build
the pilot-link package.

%description devel -l es.UTF-8
Este paquete contiene los archivos de inclusión necesarios para crear
aplicaciones Pilot.

%description devel -l pl.UTF-8
Ten pakiet zawiera pliki nagłówkowe używane przy budowaniu pakietu
pilot-link.

%description devel -l pt_BR.UTF-8
Este pacote contém os arquivos de inclusão necessários para gerar
aplicações Pilot.

%description devel -l ru.UTF-8
Этот пакет содержит файлы заголовков C для построения программ
взаимодействия с PalmPilot.

%description devel -l uk.UTF-8
Цей пакет містить файли заголовків C для побудови програм взаємодії з
PalmPilot.

%package static
Summary:	Pilot link static libraries
Summary(es.UTF-8):	Bibliotecas estáticas necesarias para crear aplicaciones Pilot
Summary(pl.UTF-8):	Statyczne biblioteki pilot-link
Summary(pt_BR.UTF-8):	Bibliotecas estáticas necessárias para gerar aplicações Pilot
Summary(ru.UTF-8):	Статические библиотеки для разработки программ взаимодействия с PalmPilot
Summary(uk.UTF-8):	Статичні бібліотеки для розробки програм взаємодії з PalmPilot
Group:		Development/Libraries
Requires:	%{name}-devel = %{version}-%{release}

%description static
Pilot link static libraries.

%description static -l es.UTF-8
Este paquete contiene las bibliotecas estáticas necesarias para crear
aplicaciones Pilot.

%description static -l pl.UTF-8
Statyczne biblioteki pilot-link.

%description static -l pt_BR.UTF-8
Este pacote contém as bibliotecas estáticas necessárias para gerar
aplicações Pilot.

%description static -l ru.UTF-8
Этот пакет содержит статические библиотеки для построения программ
взаимодействия с PalmPilot.

%description static -l uk.UTF-8
Цей пакет містить статичні бібліотеки для побудови програм взаємодії з
PalmPilot.

%package -n perl-PDA-Pilot
Summary:	PDA::Pilot - Perl binding to pilot-link library
Summary(pl.UTF-8):	PDA::Pilot - wiązanie Perla do biblioteki pilot-link
Group:		Development/Languages/Perl
Requires:	%{name}-libs = %{version}-%{release}

%description -n perl-PDA-Pilot
PDA::Pilot - Perl binding to pilot-link library.

%description -n perl-PDA-Pilot -l pl.UTF-8
PDA::Pilot - wiązanie Perla do biblioteki pilot-link.

%package -n python3-pilot-link
Summary:	Python binding to pilot-link library
Summary(pl.UTF-8):	Wiązanie Pythona do biblioteki pilot-link
Group:		Libraries/Python
Requires:	%{name}-libs = %{version}-%{release}
Obsoletes:	python-pilot-link < 0.15.0-1

%description -n python3-pilot-link
Python binding to pilot-link library.

%description -n python3-pilot-link -l pl.UTF-8
Wiązanie Pythona do biblioteki pilot-link.

%prep
%setup -q
%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1

%if "%{_lib}" != "lib"
%{__sed} -i -e 's#/lib\>#/%{_lib}#g' m4/python.m4
%endif

# script that produces a script - has additional shebang embedded inside
%{__sed} -i -e 's,^#!/usr/bin/env perl,#!%{__perl},' src/pilot-ietf2datebook.pl

%{__sed} -i -e '1s,/usr/bin/env perl,%{__perl},' bindings/Perl/dump.pl

%{__rm} src/parsedate.c

%build
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
# JAVA* from the builder environment would enable Java bindings that need jni.h
%configure \
	PYTHON="%{__python3}" \
	ac_cv_lib_iconv_libiconv=no \
	JAVA= JAVAC= JAR= \
	%{!?debug:--disable-debug} \
	--enable-conduits \
	--enable-libusb \
	--enable-threads \
	--with-bluez \
	--without-included-popt \
	%{?with_perl:--with-perl} \
	%{?with_python:--with-python} \
	--with-tcl=%{!?with_tcl:no}%{?with_tcl:%{_ulibdir}}

# perl part fails with -jN > 1
%{__make} -j1 \
	LIBDIR="%{_datadir}"

%if %{with tests}
%{__make} -j1 check
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%if %{with perl}
%{__rm} $RPM_BUILD_ROOT%{perl_archlib}/perllocal.pod
%{__rm} $RPM_BUILD_ROOT%{perl_vendorarch}/auto/PDA/Pilot/.packlist
%endif

%if %{with python}
%py3_comp $RPM_BUILD_ROOT%{py3_sitedir}
%py3_ocomp $RPM_BUILD_ROOT%{py3_sitedir}
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post	libs -p /sbin/ldconfig
%postun	libs -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc ChangeLog README* doc/README.usb doc/README.debugging NEWS
%attr(755,root,root) %{_bindir}/pilot-*
%{_datadir}/pilot-link
%{_mandir}/man1/ietf2datebook.1*
%{_mandir}/man1/pilot-*.1*
%{_mandir}/man7/pilot-link.7*

%files libs
%defattr(644,root,root,755)
%attr(755,root,root) %{_libdir}/libpisock.so.*.*.*
%attr(755,root,root) %ghost %{_libdir}/libpisock.so.9
%attr(755,root,root) %{_libdir}/libpisync.so.*.*.*
%attr(755,root,root) %ghost %{_libdir}/libpisync.so.1

%files devel
%defattr(644,root,root,755)
%attr(755,root,root) %{_libdir}/libpisock.so
%attr(755,root,root) %{_libdir}/libpisync.so
%{_libdir}/libpisock.la
%{_libdir}/libpisync.la
%{_includedir}/pi-*.h
%{_aclocaldir}/pilot-link.m4
%{_pkgconfigdir}/pilot-link.pc

%files static
%defattr(644,root,root,755)
%{_libdir}/libpisock.a
%{_libdir}/libpisync.a

%if %{with perl}
%files -n perl-PDA-Pilot
%defattr(644,root,root,755)
%dir %{perl_vendorarch}/PDA
%{perl_vendorarch}/PDA/Pilot.pm
%{perl_vendorarch}/PDA/dump.pl
%dir %{perl_vendorarch}/auto/PDA
%dir %{perl_vendorarch}/auto/PDA/Pilot
%attr(755,root,root) %{perl_vendorarch}/auto/PDA/Pilot/Pilot.so
%{perl_vendorarch}/auto/PDA/Pilot/autosplit.ix
%{_mandir}/man3/PDA::Pilot.3pm*
%endif

%if %{with python}
%files -n python3-pilot-link
%defattr(644,root,root,755)
%attr(755,root,root) %{py3_sitedir}/_pisock.cpython-*.so
%{py3_sitedir}/pisock.py
%{py3_sitedir}/pisockextras.py
%{py3_sitedir}/__pycache__/pisock*.py[co]
%{py3_sitedir}/python_libpisock-%{version}-py*.egg-info
%endif
