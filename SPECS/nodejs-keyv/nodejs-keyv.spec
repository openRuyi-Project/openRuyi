# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-keyv
Version:        5.6.0
Release:        %autorelease
Summary:        Simple key-value storage with support for multiple backends
License:        MIT
URL:            https://github.com/jaredwray/keyv
VCS:            git:https://github.com/jaredwray/keyv.git
#!RemoteAsset:  sha256:271f0d0a909ad9eaacdb952d76cc00c09a7bdbddd5b163bb1ecbe71167a860e0
Source0:        https://registry.npmjs.org/keyv/-/keyv-5.6.0.tgz
Provides:       npm(keyv) = 5.6.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@keyv/serialize) = 1.1.1
Requires:       npm(@keyv/serialize) = 1.1.1

%description
Simple key-value storage with support for multiple backends

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/keyv/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/keyv/package.json

%files
%{_prefix}/lib/node_modules/keyv

%changelog
%autochangelog
