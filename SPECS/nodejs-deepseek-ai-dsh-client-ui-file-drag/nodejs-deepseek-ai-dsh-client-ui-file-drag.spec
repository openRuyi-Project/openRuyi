# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-file-drag
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Application-owned file drag transfers and localized failure feedback
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:aaff9a3c061a734e65a2f8cc22914beedf73a2c942c12e4734acfc4b6e09a0d3
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-file-drag/-/dsh-client-ui-file-drag-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-file-drag) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Application-owned file drag transfers and localized failure feedback

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-file-drag/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-file-drag/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-file-drag

%changelog
%autochangelog
