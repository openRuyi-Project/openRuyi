# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-figures
Version:        6.1.0
Release:        %autorelease
Summary:        Unicode symbols with fallbacks for older terminals
License:        MIT
URL:            sindresorhus/figures
VCS:            git:sindresorhus/figures.git
#!RemoteAsset:  sha256:b7a74b1e9142446e2056e586e16d12cc01b273739f46ae61732465ad8e3bd037
Source0:        https://registry.npmjs.org/figures/-/figures-6.1.0.tgz
Provides:       npm(figures) = 6.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(is-unicode-supported) = 2.1.0
Requires:       npm(is-unicode-supported) = 2.1.0

%description
Unicode symbols with fallbacks for older terminals

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/figures/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/figures/package.json

%files
%{_prefix}/lib/node_modules/figures

%changelog
%autochangelog
