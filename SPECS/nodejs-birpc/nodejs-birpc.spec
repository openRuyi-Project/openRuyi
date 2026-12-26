# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-birpc
Version:        4.2.0
Release:        %autorelease
Summary:        Message based Two-way remote procedure call
License:        MIT
URL:            https://github.com/antfu-collective/birpc
VCS:            git:https://github.com/antfu-collective/birpc.git
#!RemoteAsset:  sha256:8c08edf142a5deb2cce52bc315d6b0346c03233323488e09c7369e57c1ca0304
Source0:        https://registry.npmjs.org/birpc/-/birpc-4.2.0.tgz
Provides:       npm(birpc) = 4.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Message based Two-way remote procedure call

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/birpc/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/birpc/package.json

%files
%{_prefix}/lib/node_modules/birpc

%changelog
%autochangelog
