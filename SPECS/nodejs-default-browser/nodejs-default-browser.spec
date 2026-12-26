# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-default-browser
Version:        5.5.1
Release:        %autorelease
Summary:        Get the default browser
License:        MIT
URL:            sindresorhus/default-browser
VCS:            git:sindresorhus/default-browser.git
#!RemoteAsset:  sha256:f652df8a6cbabd3e0eaf563fb1868041ac429d87b04d7a94ff9498ed975a6bdf
Source0:        https://registry.npmjs.org/default-browser/-/default-browser-5.5.1.tgz
Provides:       npm(default-browser) = 5.5.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(bundle-name) = 4.1.1
BuildRequires:  npm(default-browser-id) = 5.0.1
Requires:       npm(bundle-name) = 4.1.1
Requires:       npm(default-browser-id) = 5.0.1

%description
Get the default browser

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/default-browser/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/default-browser/package.json

%files
%{_prefix}/lib/node_modules/default-browser

%changelog
%autochangelog
