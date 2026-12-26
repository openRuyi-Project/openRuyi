# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-safe-buffer
Version:        5.2.1
Release:        %autorelease
Summary:        Safer Node.js Buffer API
License:        MIT
URL:            https://github.com/feross/safe-buffer
VCS:            git:https://github.com/feross/safe-buffer.git
#!RemoteAsset:  sha256:4072665ca060f619de32a82e244b89432018b23705c2af3118d35f84393a3689
Source0:        https://registry.npmjs.org/safe-buffer/-/safe-buffer-5.2.1.tgz
Provides:       npm(safe-buffer) = 5.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Safer Node.js Buffer API

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/safe-buffer/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/safe-buffer/package.json

%files
%{_prefix}/lib/node_modules/safe-buffer

%changelog
%autochangelog
