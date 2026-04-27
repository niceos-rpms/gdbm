%bcond_with 32bit

Name:           gdbm
Version:        1.26
Release:        1%{?dist}
Summary:        GNU dbm database library
Summary(ru):    Библиотека для работы с базами данных GNU dbm
License:        GPL-3.0-or-later
URL:            http://www.gnu.org/software/gdbm
Source0:        http://ftp.gnu.org/gnu/gdbm/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
GDBM (GNU Database Manager) is a library for creating and managing simple
key-value databases. It provides an efficient way to store and retrieve data,
which is useful for applications that need fast access to persistent mappings.

%description -l ru
GDBM (GNU Database Manager) — это библиотека для создания и управления базами
данных формата «ключ-значение». Она предоставляет простой и эффективный способ
хранения и извлечения данных, что полезно для приложений, которым требуется
быстрый доступ к данным.

%package        devel
Summary:        Development files for the GDBM library
Summary(ru):    Файлы разработки для библиотеки GDBM
Requires:       %{name} = %{version}-%{release}

%description    devel
This package contains development files for GDBM, including headers and static
libraries required to build applications that use GDBM.

%description -l ru devel
Этот пакет содержит файлы разработки для библиотеки GDBM, включая заголовочные
файлы и библиотеки для статической компоновки. Он необходим для разработки
приложений, использующих GDBM.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q -n %{name}-%{version}

%build
mkdir -pv build64
pushd build64
%configure64 \
    --enable-libgdbm-compat \
    --disable-static \
    --disable-silent-rules
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
CC="gcc -m32" CXX="g++ -m32" ../configure \
    --host=i686-pc-linux-gnu \
    --prefix=/usr            \
    --libdir=/usr/lib32      \
    --disable-static         \
    --enable-libgdbm-compat
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif
rm -rf %{buildroot}%{_infodir}

%check
make %{?_smp_mflags} check

%ldconfig_scriptlets

%files
%defattr(-,root,root)
%{_bindir}/*
%attr(0755,root,root) %{_libdir}/*.so.*
%{_mandir}/man1/*
%{_datadir}/locale/*/LC_MESSAGES/*

%files devel
%defattr(-,root,root)
%{_libdir}/*.so
%{_includedir}/*
%{_mandir}/man3/*

%if %{with 32bit}
%files_32bit
# RU: Содержимое 32-bit подпакета задаётся макросами NiceOS.
# EN: The 32-bit subpackage contents are handled by NiceOS macros.
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 1.26-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
