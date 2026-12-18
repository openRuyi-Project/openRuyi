# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           authselect
Version:        1.8.0
Release:        %autorelease
Summary:        A tool to select system authentication and identity sources
License:        GPL-3.0-or-later
URL:            https://github.com/authselect/authselect
#!RemoteAsset:  sha256:2219a37cb3cd9ab5ae271c7a03c5dc0d2458ffb922f67def5b89a3a065662697
Source0:        https://github.com/authselect/authselect/archive/%{version}/authselect-%{version}.tar.gz
Source1:        openruyi-local-README
Source2:        openruyi-local-REQUIREMENTS
Source3:        openruyi-local-dconf-db
Source4:        openruyi-local-dconf-locks
Source5:        openruyi-local-fingerprint-auth
Source7:        openruyi-local-password-auth
Source8:        openruyi-local-postlogin
Source10:       openruyi-local-system-auth
Source11:       openruyi-authselect.conf
BuildSystem:    autotools

BuildOption(conf):  --disable-rpath
BuildOption(conf):  --disable-static
BuildOption(conf):  --with-completion-dir=%{bash_completions_dir}
BuildOption(conf):  --with-pythonbin=%{__python3}
BuildOption(conf):  --disable-nls
BuildOption(conf):  --with-systemd-service-dir=%{_unitdir}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconfig(popt)
BuildRequires:  pkgconfig(cmocka)
BuildRequires:  m4
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(libselinux)
BuildRequires:  chrpath

Requires:       grep
Requires:       sed
Requires:       gawk
Requires:       coreutils
Requires:       findutils

%description
Authselect is a tool to configure system authentication and identity sources
from a list of supported profiles. It replaces the legacy authconfig tool.

%package        -n openruyi-authselect-profiles
Summary:        openRuyi vendor authselect profiles
Requires:       authselect = %{version}-%{release}
Requires:       libpwquality
Requires:       systemd-pam
BuildArch:      noarch

%description    -n openruyi-authselect-profiles
This package ships the vendor-owned authselect profiles used by openRuyi.
It provides the openruyi-local base profile under
/usr/share/authselect/vendor and keeps the distro authentication policy
separate from the authselect tool itself.

%package        devel
Summary:        Development files for the authselect library
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the development library files and headers for the
authselect tool, used for developing front-ends.

%conf -p
autoreconf -ivf

%install -a
# fix error  0001: file '/usr/bin/authselect' contains a standard runpath '/usr/lib64' in [/usr/lib64]
chrpath -d %{buildroot}%{_bindir}/authselect

rm -fr %{buildroot}%{_datadir}/doc/%{name}

install -d -m 0755 %{buildroot}%{_datadir}/authselect/vendor/openruyi-local
install -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/README
install -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/REQUIREMENTS
install -m 0644 %{SOURCE3} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/dconf-db
install -m 0644 %{SOURCE4} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/dconf-locks
install -m 0644 %{SOURCE5} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/fingerprint-auth
install -m 0644 %{SOURCE7} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/password-auth
install -m 0644 %{SOURCE8} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/postlogin
install -m 0644 %{SOURCE10} %{buildroot}%{_datadir}/authselect/vendor/openruyi-local/system-auth

for template in nsswitch.conf smartcard-auth switchable-auth; do
    ln -s "../../default/local/$template" "%{buildroot}%{_datadir}/authselect/vendor/openruyi-local/$template"
done
install -m 0644 %{SOURCE11} %{buildroot}%{_datadir}/authselect/authselect.conf

%preun
# This script must be executed before any files are removed.
if [ $1 == 0 ] ; then
    # Remove authselect symbolic links so all authselect files can be
    # deleted safely. If this fail, the uninstallation must fail to avoid
    # breaking the system by removing PAM files. However, the command can
    # only fail if it can not write to the file system.
    %{_bindir}/authselect opt-out || exit 1
fi

%preun -n openruyi-authselect-profiles
if [ $1 == 0 ] ; then
    current_profile="$("%{_bindir}/authselect" current --raw 2>/dev/null || :)"
    case "$current_profile" in
        openruyi-local|openruyi-local\ *)
            %{_bindir}/authselect opt-out || exit 1
            ;;
    esac
fi

%posttrans
%{_bindir}/authselect current --raw >/dev/null
case $? in
    0) %{_bindir}/authselect apply-changes || exit 1 ;;
    2) ;; # No profile selected.
    *) exit 1 ;;
esac

%posttrans -n openruyi-authselect-profiles
%{_bindir}/authselect check >/dev/null
case $? in
    0|2|3) exit 0 ;; # Managed, unmanaged or invalid: do not select a profile.
    6) ;;            # No configuration detected.
    *) exit 1 ;;
esac

# The upstream existence check follows symlinks. Preserve dangling links too.
etc=%{_sysconfdir}
for name in system-auth password-auth fingerprint-auth smartcard-auth switchable-auth postlogin; do
    if [ -L "$etc/pam.d/$name" ] || [ -L "$etc/authselect/$name" ]; then
        echo "authselect: preserving existing link for $name" >&2
        exit 0
    fi
done
for path in "$etc/authselect/authselect.conf" "$etc/authselect/nsswitch.conf" \
            "$etc/authselect/dconf-db" "$etc/authselect/dconf-locks" \
            "$etc/nsswitch.conf" "$etc/dconf/db/distro.d/20-authselect" \
            "$etc/dconf/db/distro.d/locks/20-authselect"; do
    if [ -L "$path" ]; then
        echo "authselect: preserving existing link $path" >&2
        exit 0
    fi
done
%{_bindir}/authselect select @system-default --force || exit 1
%{_bindir}/authselect check || exit 1

%files
%license COPYING
%doc README.md
%dir %{_sysconfdir}/authselect
%dir %{_sysconfdir}/authselect/custom
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/authselect.conf
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/dconf-db
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/dconf-locks
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/fingerprint-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/nsswitch.conf
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/password-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/postlogin
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/smartcard-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/system-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/nsswitch.conf
%ghost %attr(0644,root,root) %{_sysconfdir}/pam.d/fingerprint-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/pam.d/password-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/pam.d/postlogin
%ghost %attr(0644,root,root) %{_sysconfdir}/pam.d/smartcard-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/pam.d/system-auth
%dir %{_localstatedir}/lib/authselect
%ghost %attr(0755,root,root) %{_localstatedir}/lib/authselect/backups/
%dir %{_datadir}/authselect
%dir %{_datadir}/authselect/vendor
%dir %{_datadir}/authselect/default
%{_datadir}/authselect/default/*
%{_bindir}/authselect
%{_libdir}/libauthselect.so.*
%{bash_completions_dir}/authselect.bash
%{_datadir}/authselect/checksum
%{_unitdir}/authselect-apply-changes.service
%{_unitdir}/authselect-first-boot.service
%ghost %attr(0644,root,root) %{_sysconfdir}/authselect/switchable-auth
%ghost %attr(0644,root,root) %{_sysconfdir}/pam.d/switchable-auth

%files -n openruyi-authselect-profiles
%{_datadir}/authselect/authselect.conf
%dir %{_datadir}/authselect/vendor/openruyi-local
%{_datadir}/authselect/vendor/openruyi-local/*

%files devel
%{_includedir}/authselect.h
%{_libdir}/libauthselect.so
%{_libdir}/pkgconfig/authselect.pc

%changelog
%autochangelog
