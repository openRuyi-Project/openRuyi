# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-yocto-queue
Version:        1.2.2
Release:        %autorelease
Summary:        Tiny queue data structure
License:        MIT
URL:            sindresorhus/yocto-queue
VCS:            git:sindresorhus/yocto-queue.git
#!RemoteAsset:  sha256:2cf59a79169d3872e66b05523f3861b069fd9cb8faa7643b62ef99391e78d94a
Source0:        https://registry.npmjs.org/yocto-queue/-/yocto-queue-1.2.2.tgz
Provides:       npm(yocto-queue) = 1.2.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Tiny queue data structure

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/yocto-queue/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/yocto-queue/package.json

%files
%{_prefix}/lib/node_modules/yocto-queue

%changelog
%autochangelog
