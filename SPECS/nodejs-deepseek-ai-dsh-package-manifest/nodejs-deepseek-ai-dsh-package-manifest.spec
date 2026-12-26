# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-package-manifest
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shared type declarations for package.json.dsh configuration fields
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:e801fa7980e3e736920aa18d62662a25475b04f0ee33aba9abacb3580e27dcd7
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-package-manifest/-/dsh-package-manifest-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Shared type declarations for package.json.dsh configuration fields

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-package-manifest/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-package-manifest/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-package-manifest

%changelog
%autochangelog
