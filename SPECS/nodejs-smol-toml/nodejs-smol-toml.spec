# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smol-toml
Version:        1.9.1
Release:        %autorelease
Summary:        A small, fast, and correct TOML parser/serializer
License:        BSD-3-Clause
URL:            github:squirrelchat/smol-toml
VCS:            git:github:squirrelchat/smol-toml.git
#!RemoteAsset:  sha256:904d18e97d9d340594f1c157ba332e6f59a1d8effeb595babf4db0d9436a9b06
Source0:        https://registry.npmjs.org/smol-toml/-/smol-toml-1.9.1.tgz
Provides:       npm(smol-toml) = 1.9.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A small, fast, and correct TOML parser/serializer

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/smol-toml/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/smol-toml/package.json

%files
%{_prefix}/lib/node_modules/smol-toml

%changelog
%autochangelog
