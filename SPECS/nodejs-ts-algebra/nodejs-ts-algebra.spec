# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ts-algebra
Version:        2.0.0
Release:        %autorelease
Summary:        Types on steroids 💊
License:        MIT
URL:            https://github.com/ThomasAribart/ts-algebra
VCS:            git:https://github.com/ThomasAribart/ts-algebra.git
#!RemoteAsset:  sha256:50fc8e452ad8356bd4a08228c74aadf39f4590e416149308231049980e91dd38
Source0:        https://registry.npmjs.org/ts-algebra/-/ts-algebra-2.0.0.tgz
Provides:       npm(ts-algebra) = 2.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Types on steroids 💊

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ts-algebra/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ts-algebra/package.json

%files
%{_prefix}/lib/node_modules/ts-algebra

%changelog
%autochangelog
