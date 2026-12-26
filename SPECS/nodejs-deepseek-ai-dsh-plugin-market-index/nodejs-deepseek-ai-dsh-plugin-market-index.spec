# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-plugin-market-index
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Plugin market index format 1: JSON validation, relative icon resolution, and pinned install arguments
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:98c05aae61c1b0019272085e9b4dde5f9eb9c40f2f2fb08931d1ed421b7ab53e
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-plugin-market-index/-/dsh-plugin-market-index-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-plugin-market-index) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
BuildRequires:  npm(semver) = 7.8.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
Requires:       npm(semver) = 7.8.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Plugin market index format 1: JSON validation, relative icon resolution, and pinned install arguments

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-market-index/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-market-index/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-market-index

%changelog
%autochangelog
