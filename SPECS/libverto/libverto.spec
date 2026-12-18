# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond glib 0
%bcond libevent 0

# Keep the adapter transition cutoff independent of future releases.
%global module_transition_evr 0.3.2-6

Name:           libverto
Version:        0.3.2
Release:        %autorelease
Summary:        Main loop abstraction library
License:        MIT
URL:            https://github.com/latchset/libverto
#!RemoteAsset:  sha256:8d1756fd704f147549f606cd987050fb94b0b1ff621ea6aa4d6bf0b74450468a
Source0:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.gz
# Recheck upstream libverto-*.pc.in on upgrade.
Source1:        libverto-module.pc.in
BuildSystem:    autotools

BuildOption(conf):  --disable-static
BuildOption(conf):  --with-pthread
BuildOption(conf):  --with-libev
BuildOption(conf):  --with-glib=%{?with_glib:yes}%{!?with_glib:no}
BuildOption(conf):  --with-libevent=%{?with_libevent:yes}%{!?with_libevent:no}

BuildRequires:  make
BuildRequires:  pkgconfig(libev)
%if %{with glib}
BuildRequires:  pkgconfig(glib-2.0)
%endif
%if %{with libevent}
BuildRequires:  pkgconfig(libevent) >= 2.0
%endif

%description
libverto provides a way for libraries to expose asynchronous interfaces
without having to choose a particular event loop, offloading this
decision to the end application which consumes the library.

Applications should depend on a specific module or on libverto-module-base
for I/O, timeouts and signals. The default build ships the libev module.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%if %{with glib}
%package        glib
Summary:        glib module for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    glib
Module for %{name} which provides integration with glib.

The GLib adapter does not implement signal events.

%package        glib-devel
Summary:        Development files for %{name}-glib
Requires:       %{name}-glib%{?_isa} = %{version}-%{release}
Requires:       %{name}-devel%{?_isa} = %{version}-%{release}

%description    glib-devel
The %{name}-glib-devel package contains libraries and header files for
developing applications that use %{name}-glib.
%endif

%if %{with libevent}
%package        libevent
Summary:        libevent module for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       %{name}-module-base = %{version}-%{release}

%description    libevent
Module for %{name} which provides integration with libevent.

%package        libevent-devel
Summary:        Development files for %{name}-libevent
Requires:       %{name}-libevent%{?_isa} = %{version}-%{release}
Requires:       %{name}-devel%{?_isa} = %{version}-%{release}

%description    libevent-devel
The %{name}-libevent-devel package contains libraries and header files for
developing applications that use %{name}-libevent.
%endif

%package        libev
Summary:        libev module for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       %{name}-module-base = %{version}-%{release}
# Move pre-transition installations to a working module, not just the core.
%if %{without glib}
Obsoletes:      %{name}-glib < %{module_transition_evr}
%endif
%if %{without libevent}
Obsoletes:      %{name}-libevent < %{module_transition_evr}
%endif

%description    libev
Module for %{name} which provides integration with libev.

This package provides %{name}-module-base since it supports io, timeout
and signal.

%package        libev-devel
Summary:        Development files for %{name}-libev
Requires:       %{name}-libev%{?_isa} = %{version}-%{release}
Requires:       %{name}-devel%{?_isa} = %{version}-%{release}
%if %{without glib}
Obsoletes:      %{name}-glib-devel < %{module_transition_evr}
%endif
%if %{without libevent}
Obsoletes:      %{name}-libevent-devel < %{module_transition_evr}
%endif

%description    libev-devel
The %{name}-libev-devel package contains libraries and header files for
developing applications that use %{name}-libev.

%prep -a
module_pc() {
    sed -e "s/@MODULE@/$1/g" -e "s/@BACKEND_PC@/$2/g" \
        "%{SOURCE1}" > "libverto-$1.pc.in"
}
module_pc libev    libev
module_pc glib     glib-2.0
module_pc libevent libevent

%check -a
export PKG_CONFIG_PATH=%{buildroot}%{_libdir}/pkgconfig
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}

# krb5 and gssproxy rely on automatic backend selection.
%{__cc} -o check-default -x c - $(pkg-config --define-prefix --cflags --libs libverto) <<'EOF'
#include <verto.h>
int main(void) {
    verto_ctx *ctx = verto_default(0, VERTO_EV_TYPE_IO | VERTO_EV_TYPE_TIMEOUT | VERTO_EV_TYPE_SIGNAL);
    if (!ctx) return 1;
    verto_free(ctx);
    return 0;
}
EOF
./check-default

# Keep this test in sync with Source1 until upstream fixes libverto-*.pc.in.
%{__cc} -o check-libev -x c - $(pkg-config --define-prefix --cflags --libs libverto-libev) <<'EOF'
#include <verto-libev.h>
int main(void) {
    verto_ctx *ctx = verto_new_libev();
    if (!ctx) return 1;
    verto_free(ctx);
    return 0;
}
EOF
./check-libev

%files
%doc AUTHORS ChangeLog NEWS README
%license COPYING
%{_libdir}/%{name}.so.*

%files devel
%{_includedir}/verto.h
%{_includedir}/verto-module.h
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%if %{with glib}
%files glib
%{_libdir}/%{name}-glib.so.*

%files glib-devel
%{_includedir}/verto-glib.h
%{_libdir}/%{name}-glib.so
%{_libdir}/pkgconfig/%{name}-glib.pc
%endif

%if %{with libevent}
%files libevent
%{_libdir}/%{name}-libevent.so.*

%files libevent-devel
%{_includedir}/verto-libevent.h
%{_libdir}/%{name}-libevent.so
%{_libdir}/pkgconfig/%{name}-libevent.pc
%endif

%files libev
%{_libdir}/%{name}-libev.so.*

%files libev-devel
%{_includedir}/verto-libev.h
%{_libdir}/%{name}-libev.so
%{_libdir}/pkgconfig/%{name}-libev.pc

%changelog
%autochangelog
