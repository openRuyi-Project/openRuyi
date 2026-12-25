# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           podman
Version:        6.2.0
Release:        %autorelease
Summary:        Manage containers, images, pods, and their volumes
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT AND MPL-2.0
URL:            https://podman.io/
VCS:            git:https://github.com/podman-container-tools/podman
#!RemoteAsset:  sha256:cb182273c5c5e3ea079f8f88a9a30a574d247f80e0b9dd9c02df1d2e6f6f3705
Source0:        https://github.com/podman-container-tools/podman/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    autotools

BuildOption(build):  BUILDFLAGS=-trimpath
BuildOption(build):  PREFIX=%{_prefix}
BuildOption(build):  BINDIR=%{_bindir}
BuildOption(build):  TMPFILESDIR=%{_tmpfilesdir}
BuildOption(build):  MANDIR=%{_mandir}
BuildOption(build):  ETCDIR=%{_sysconfdir}
BuildOption(build):  LIBEXECDIR=%{_libexecdir}
BuildOption(install):  install.completions
BuildOption(install):  PREFIX=%{_prefix}
BuildOption(install):  BINDIR=%{_bindir}
BuildOption(install):  TMPFILESDIR=%{_tmpfilesdir}
BuildOption(install):  MANDIR=%{_mandir}
BuildOption(install):  ETCDIR=%{_sysconfdir}
BuildOption(install):  LIBEXECDIR=%{_libexecdir}

BuildRequires:  gcc
BuildRequires:  go >= 1.26.8
BuildRequires:  groff
BuildRequires:  make
BuildRequires:  man
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(gpgme)
BuildRequires:  pkgconfig(libbtrfsutil)
BuildRequires:  pkgconfig(libseccomp)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  python
BuildRequires:  systemd-rpm-macros

Conflicts:      buildah < 1.44.0
Conflicts:      skopeo < 1.23.0
Requires:       aardvark-dns >= 2.0.0
Requires:       containers-common >= 0.68.0
Requires:       conmon
Requires:       crun
Requires:       netavark >= 2.0.0
Requires:       passt
Requires:       tini

%description
Podman (the POD MANager) is a tool for managing containers and images,
volumes mounted into those containers, and pods made from groups of
containers.

# no configure scripts
%conf

%install -a
ln -s %{_bindir}/tini %{buildroot}%{_libexecdir}/podman/catatonit

%check
./bin/podman --version
./bin/podman-remote --version

%files
%doc README.md CONTRIBUTING.md install.md transfer.md
%license LICENSE vendor/modules.txt
%{_bindir}/podman
%{_bindir}/podman-remote
%{_bindir}/podmansh
%{_datadir}/bash-completion/completions/podman*
%{_datadir}/fish/vendor_completions.d/podman*.fish
%{_datadir}/zsh/site-functions/_podman*
%dir %{_libexecdir}/podman
%{_libexecdir}/podman/catatonit
%{_libexecdir}/podman/quadlet
%{_libexecdir}/podman/rootlessport
%{_mandir}/man*/podman*
%{_mandir}/man5/quadlet.5.*
%{_systemdgeneratordir}/podman-system-generator
%{_systemdusergeneratordir}/podman-user-generator
%{_tmpfilesdir}/podman.conf
%{_unitdir}/podman*
%{_userunitdir}/podman*

%changelog
%autochangelog
